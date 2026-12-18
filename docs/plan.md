# Plan — AgentBourse

## Où on en est (20/11/2026)
- **Analyseur halal** (`python analyser.py "nom"`) : 5 normes, échelle de conformité, purification ; 3 vérifications (notre calcul + détecteur d'activités cachées, avis de 4 fonds islamiques, liste ONU). Règle : jamais d'avis positif sans un fonds islamique qui garde l'action, jamais pour une entreprise citée par l'ONU.
- **Simulation en argent fictif** (`python simuler.py`), **panier filtré** (`python simuler_panier.py`), **tableau de bord** Streamlit (`.venv/Scripts/streamlit run app.py`).
- **Indice AgentBourse** : 501 actions retenues, portefeuille fictif suivi chaque soir par GitHub Actions (`agent_quotidien.py`, résultats dans `indice/`).
- Détail de fonctionnement : `docs/fonctionnement-v1.md`. Chiffres et étapes datés : `docs/historique.md`.

## Prochaine étape
- **Météo des actualités** (18/12) : chaque soir, `recuperer_actualites.py` rassemble les titres (8 médias + Yahoo pour les 15 plus grosses lignes), puis Claude Haiku (via l'abonnement de Salahdin, secret `CLAUDE_CODE_OAUTH_TOKEN`) écrit `indice/meteo.md` et `indice/meteo.csv`. **Mode observateur** : ne touche pas au portefeuille. Dans 1 à 2 mois, comparer les niveaux de risque aux mouvements réels avant de le laisser agir.
- Agent du soir réparé le 18/12 (iShares a changé son site le 9/12 ; on lit maintenant ses données JSON). Si un mail « failed » revient : `gh run view <id> --log-failed`.
- Une même entreprise peut entrer deux fois (ex. Samsung actions ordinaires et préférentielles) : à regrouper.
- Mettre le tableau de bord en ligne (Streamlit Community Cloud, gratuit) pour le CV.
- Vérifier la mise à jour 2026 de la base ONU des colonies (214 entreprises annoncées) et compléter la liste.
- Faire relire l'échelle et la légende par Salahdin (et si possible par une personne de savoir).
- Améliorer le détecteur : 16 cas graves lui échappent encore (Coca-Cola, Nestlé, Pfizer, ADP…), voir `docs/comparaison-etf.md`.
- Comparer nos résultats à la liste officielle malaisienne (publiée deux fois par an) pour mesurer nos erreurs.
- Partie 2 : la simulation en argent fictif (voir plus bas).

## Plus tard (V2)
- Copier les dépôts 13F de grands investisseurs (filtrés halal).
- Résumé d'actualité optionnel avec Haiku 5.5.
- README pour recruteur : captures, résultats chiffrés, démo en ligne (Streamlit Community Cloud).

## Décisions prises
- Argent **fictif uniquement**, aucun ordre réel, aucun conseil personnalisé.
- Le programme ne dit jamais « halal » tout court : il dit **selon quelle norme**, avec une légende et un avertissement (outil de tri, ne remplace pas un savant).
- Le niveau le plus haut s'appelle « Conforme à l'unanimité » et pas « 100 % halal » : les chiffres viennent de Yahoo Finance et peuvent être faux ou incomplets.
- Données : Yahoo Finance (monde entier) plutôt que la SEC (États-Unis seulement).
- Pas d'appel IA dans le moteur de calcul halal ; l'IA lit seulement les nouvelles, à côté (décidé le 18/12). Nombres réglables dans `agentbourse/config.py`.
- Dépôt public : aucune clé ni donnée perso dans le code.
