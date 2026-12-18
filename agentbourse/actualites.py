"""Nouvelles du soir : titres des médias et nouvelles des plus grosses actions du portefeuille.

Ce module ne fait que rassembler les titres dans un fichier texte. C'est Claude, dans
l'agent du soir sur GitHub, qui les lit et écrit la « météo des actualités ».
"""
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import yfinance as yf

from agentbourse import config

FICHIER = Path(__file__).parent.parent / "donnees_actualites" / "du_jour.md"


@dataclass
class Nouvelle:
    source: str
    titre: str
    date: datetime


def _date_rss(texte: str | None) -> datetime | None:
    try:
        return parsedate_to_datetime(texte) if texte else None
    except (TypeError, ValueError):
        return None


def lire_rss(source: str, contenu: bytes, depuis: datetime) -> list[Nouvelle]:
    """Garde les titres récents d'un flux RSS, les plus récents d'abord."""
    nouvelles = []
    for item in ET.fromstring(contenu).iter("item"):
        titre, quand = (item.findtext("title") or "").strip(), _date_rss(item.findtext("pubDate"))
        if titre and quand and quand >= depuis:
            nouvelles.append(Nouvelle(source, titre, quand))
    nouvelles.sort(key=lambda n: n.date, reverse=True)
    return nouvelles[:config.ACTUALITES_PAR_FLUX]


def nouvelles_medias(depuis: datetime) -> tuple[list[Nouvelle], list[str]]:
    nouvelles, erreurs = [], []
    for source, url in config.ACTUALITES_FLUX.items():
        try:
            requete = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(requete, timeout=30) as reponse:
                nouvelles += lire_rss(source, reponse.read(), depuis)
        except Exception as erreur:  # un média en panne ne doit pas bloquer les autres
            erreurs.append(f"{source} : {erreur}")
    return nouvelles, erreurs


def nouvelles_action(symbole: str, depuis: datetime) -> list[Nouvelle]:
    nouvelles = []
    for article in yf.Ticker(symbole).news or []:
        contenu = article.get("content", article)
        try:
            quand = datetime.fromisoformat(contenu["pubDate"].replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError):
            continue
        if contenu.get("title") and quand >= depuis:
            nouvelles.append(Nouvelle(symbole, contenu["title"].strip(), quand))
    return nouvelles[:config.ACTUALITES_PAR_ACTION]


def plus_grosses_lignes(positions: dict[str, float], noms: dict[str, str]) -> list[tuple[str, str]]:
    tri = sorted(positions, key=positions.get, reverse=True)[:config.ACTUALITES_NB_ACTIONS]
    return [(s, noms.get(s, s)) for s in tri]


def rassembler(positions: dict[str, float], noms: dict[str, str], maintenant: datetime | None = None) -> str:
    """Écrit le texte que Claude lira : nouvelles du monde, puis nouvelles des actions."""
    maintenant = maintenant or datetime.now(timezone.utc)
    depuis = maintenant - timedelta(hours=config.ACTUALITES_HEURES)
    medias, erreurs = nouvelles_medias(depuis)
    texte = [f"# Nouvelles du {maintenant:%Y-%m-%d} (dernières {config.ACTUALITES_HEURES} heures)", "",
             "## Monde, économie, banques centrales", ""]
    texte += [f"- [{n.source}] {n.titre}" for n in medias] or ["- (aucune)"]
    texte += ["", "## Plus grosses actions du portefeuille fictif", ""]
    for symbole, nom in plus_grosses_lignes(positions, noms):
        try:
            titres = nouvelles_action(symbole, depuis)
        except Exception as erreur:
            erreurs.append(f"{symbole} : {erreur}")
            continue
        texte += [f"- {nom} ({symbole}) : {n.titre}" for n in titres]
    if erreurs:
        texte += ["", "## Sources indisponibles ce soir", ""] + [f"- {e}" for e in erreurs]
    return "\n".join(texte) + "\n"


def ecrire(texte: str) -> Path:
    FICHIER.parent.mkdir(exist_ok=True)
    FICHIER.write_text(texte, encoding="utf-8")
    return FICHIER
