import json

import pytest

from agentbourse import etf


def _json(**colonnes):
    points = {nom: {"value": valeurs} for nom, valeurs in colonnes.items()}
    return json.dumps({"componentsByNameMap": {"holdings": {"containersByNameMap": {
        "all": {"dataPointsByNameMap": points}}}}})


def test_lire_ishares_garde_les_actions_et_calcule_le_code_yahoo():
    texte = _json(ticker=["MSFT", "NOVO B", "USD"], exchange=["NASDAQ", "Omx Nordic Exchange Copenhagen A/S", "-"],
                  issueName=["MICROSOFT", "NOVO NORDISK", "USD CASH"], holdingPercent=[12.8, 2.5, 0.1],
                  marketCurrencyCode=["USD", "DKK", "USD"], assetClass=["Equity", "Equity", "Cash"])
    lignes = etf.lire_ishares(texte)
    assert [(l.symbole, l.nom, l.poids, l.devise) for l in lignes] == [
        ("MSFT", "MICROSOFT", 12.8, "USD"), ("NOVO-B.CO", "NOVO NORDISK", 2.5, "DKK")]


def test_lire_ishares_signale_un_format_inconnu():
    with pytest.raises(RuntimeError, match="format"):
        etf.lire_ishares("<!doctype html>")
