from datetime import datetime, timezone

from agentbourse import actualites

RSS = b"""<?xml version="1.0"?><rss><channel>
<item><title>Ancienne nouvelle</title><pubDate>Mon, 01 Dec 2026 10:00:00 GMT</pubDate></item>
<item><title>Hausse des taux</title><pubDate>Thu, 17 Dec 2026 20:30:00 GMT</pubDate></item>
<item><title>Sans date</title></item>
<item><title>Nouvelle du soir</title><pubDate>Thu, 17 Dec 2026 23:00:00 +0000</pubDate></item>
</channel></rss>"""


def test_lire_rss_garde_les_recentes_les_plus_recentes_d_abord():
    depuis = datetime(2026, 12, 17, tzinfo=timezone.utc)
    titres = [n.titre for n in actualites.lire_rss("BBC", RSS, depuis)]
    assert titres == ["Nouvelle du soir", "Hausse des taux"]


def test_plus_grosses_lignes_trie_par_valeur():
    positions = {"A": 10.0, "B": 300.0, "C": 50.0}
    assert actualites.plus_grosses_lignes(positions, {"B": "Bravo"})[:2] == [("B", "Bravo"), ("C", "C")]
