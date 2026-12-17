# Tasks — F11 : Écran tableau de bord unifié

## 1. Zone KPI du mois

- [ ] 1.1 Implémenter la zone « KPI du mois en cours » (CA, nombre de demandes, taux de conversion, comparaison N-1) en réutilisant les données du module KPI (F06) — vérification : les valeurs affichées sont identiques à celles de l'écran `/kpi` pour la même période
- [ ] 1.2 Gérer le mois sans données — vérification : ouverture sur un mois vide → affichage propre à zéro, sans erreur

## 2. Zone alertes du jour

- [ ] 2.1 Implémenter le calcul des alertes à l'affichage (factures « en_retard », demandes « recue »/« qualifiee » anciennes, chèques non déposés > 7 jours) — vérification : une situation d'alerte fictive apparaît dans la zone le jour attendu
- [ ] 2.2 Rendre chaque alerte cliquable vers le détail concerné (facture, demande, compta) — vérification : le clic ouvre bien l'élément correspondant
- [ ] 2.3 Gérer l'absence d'alertes — vérification : jour sans situation d'alerte → état vide explicite affiché

## 3. Zone prochains RDV Fotostudio

- [ ] 3.1 Implémenter la récupération des prochains RDV Fotostudio via le hub (connecteur MCP) avec cache court côté clarke — vérification : des RDV fictifs planifiés s'affichent avec date, heure et type
- [ ] 3.2 Gérer l'indisponibilité de Fotostudio — vérification : service coupé → zone affichant un message d'indisponibilité, reste de la page intact

## 4. Zone demandes en attente et assemblage

- [ ] 4.1 Implémenter la zone « demandes en attente de réponse » (statuts « recue » et « qualifiee »), cliquable vers le suivi — vérification : les demandes fictives en attente apparaissent et ouvrent le pipeline au bon endroit
- [ ] 4.2 Assembler l'écran `/` complet (remplace l'accueil minimal de F01), chaque zone chargée indépendamment — vérification : une source coupée ne masque que sa zone
- [ ] 4.3 Vérifier le responsive Mac + iPhone — vérification : la page reste lisible et utilisable sur un écran étroit sans scroll horizontal

## 5. Performance et recette

- [ ] 5.1 Mesurer le temps de chargement — vérification : page complète affichée en moins de 2 secondes en conditions normales
- [ ] 5.2 Écrire les tests automatisés de l'écran (rendu des zones, mois vide, dégradation Fotostudio) — vérification : `pytest tests/` passe
- [ ] 5.3 Rédiger la documentation de l'écran (`docs/` : contenu des zones, règles d'alertes affichées) — vérification : les règles d'alertes affichées sont documentées et alignées sur les flows de F16

## Workflow follow-up

- Fournir à Cécile les cas de tests F11 (KPI du mois affichés, alertes cliquables vers leur détail, prochains RDV Fotostudio affichés, demandes en attente visibles) avec données de test et résultat attendu.
- Recette : Cécile ouvre le dashboard et retrouve toutes ses infos au même endroit.
- Recette signée par Cécile.
- `openspec archive change f11-tableau-de-bord-unifie` après validation.
- Commit `feat: F11 écran tableau de bord unifié (@F11)`.
