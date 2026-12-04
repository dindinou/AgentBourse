# Fonctionnement de la V1 (référence)

Déplacé de `docs/plan.md` le 04/12/2026. À lire quand on touche à l'analyseur ou à la simulation.


### Partie 1 — Analyseur halal (`agentbourse/`)
- **Actions du monde entier** (Yahoo Finance), y compris les bourses des pays musulmans. Une action de pays musulman n'est pas halal d'office : elle passe le même test.
- **Recherche par nom** : la personne tape un nom, même mal écrit (« aple »). Le programme propose les actions qui ressemblent et demande « c'est bien celle-là ? ».
- **5 normes testées** (seuils dans `agentbourse/config.py`) :
  | Norme | Dette | Trésorerie et placements | Revenus d'intérêts | Comparé à |
  |---|---|---|---|---|
  | Stricte | 0 % | — | 0 % | — |
  | AAOIFI (norme 21) | < 30 % | < 30 % | < 5 % du CA | valeur en bourse |
  | S&P Shariah | < 33 % | < 33 % | < 5 % du CA | valeur en bourse moyenne sur 36 mois |
  | MSCI Islamic | < 33,33 % | < 33,33 % | < 5 % du CA | total du bilan |
  | Malaisie (SC) | < 33 % | < 33 % | < 5 % du CA | total du bilan |
  Plus, pour toutes : un secteur non interdit (banque, assurance, alcool, tabac, jeux, armement…).
- **Échelle** (expliquée dans la légende affichée en haut) :
  1. ✅ **Conforme à l'unanimité** : passe la norme stricte et les 4 autres.
  2. 🟢 **Conforme (avis majoritaire)** : passe la norme AAOIFI.
  3. 🟡 **(Conforme) avis minoritaire** : échoue à l'AAOIFI mais passe au moins une norme plus souple.
  4. 🔴 **Non conforme** : échoue partout, ou secteur interdit.
  5. ⚪ **Données insuffisantes** : on ne peut pas trancher.
- **Purification** : part du dividende à donner en aumône = revenus d'intérêts ÷ chiffre d'affaires.

### Partie 2 — Simulation en argent fictif (`agentbourse/simulation.py`, faite)
- ETF iShares MSCI World Islamic (IE00B27YCN58), cours en euros, depuis 2015.
- Stratégie A : 70 €/mois chaque mois.
- Stratégie B : « bon moment » = on garde l'argent tant que le cours est au-dessus de sa moyenne sur 200 jours, on achète tout quand il passe dessous.
- Résultat après frais (réglables) et après flat tax 31,4 %, avec une courbe.

### Tableau de bord (Streamlit, fait)
Un onglet par partie. L'analyseur y aura une barre de recherche.

