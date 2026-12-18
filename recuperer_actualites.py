"""Rassemble les nouvelles du soir dans donnees_actualites/du_jour.md (lu ensuite par Claude).

Utilisation :  python recuperer_actualites.py
"""
import sys

from agentbourse import actualites, indice

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    etat = indice.lire_etat() or {}
    noms = {l.symbole: l.nom for l in indice.lire_composition()}
    chemin = actualites.ecrire(actualites.rassembler(etat.get("portefeuille", {}), noms))
    print(f"Nouvelles écrites dans {chemin}")
