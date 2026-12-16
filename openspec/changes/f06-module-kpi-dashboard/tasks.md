# Tasks — F06 : Module KPI : tableau de bord

## 1. Service KPI et table kpis

- [ ] 1.1 Implémenter le recalcul idempotent d'un mois dans `app/services/kpi_service.py` (CA depuis les factures `payee` du mois de paiement, nb demandes, nb séances, nouveaux clients, taux conversion `acceptee/reçues`, upsert sur la ligne mois + `calcule_at`) — vérification : test automatisé — facture payée puis demande créée → ligne `kpis` du mois à jour ; second recalcul ne change rien
- [ ] 1.2 Brancher le recalcul sur les événements F03/F04 (après paiement et après création/changement de demande) + recalcul de rattrapage du mois courant à chaque consultation — vérification : test automatisé — une ligne `kpis` modifiée manuellement se corrige à la consultation suivante
- [ ] 1.3 Écrire `tests/test_kpi.py` reprenant les cas du calendrier (CA du mois depuis factures payées ; taux conversion = acceptées/reçues ; mois sans données → zéros) — vérification : `pytest tests/test_kpi.py` passe

## 2. Endpoint dashboard

- [ ] 2.1 Implémenter `GET /kpi/dashboard?periode=AAAA-MM` dans `app/routes/kpi.py` : indicateurs du mois + mêmes indicateurs du mois N-1 — vérification : test automatisé — la réponse contient les deux jeux d'indicateurs ; période invalide → `422` ; période sans données → zéros sans erreur
- [ ] 2.2 Vérifier la cohérence des tests avec la formule du calendrier (taux = demandes `acceptee` ÷ demandes reçues, `0` si aucune reçue) — vérification : le test automatisé valide la formule sur un jeu de demandes mixte (`acceptee`, `refusee`, `recue`)

## 3. Écran /kpi

- [ ] 3.1 Intégrer Chart.js localement dans `app/static/` et créer l'écran `/kpi` : graphiques CA mensuel, nombre de demandes, taux de conversion, avec série N-1 — vérification : les graphiques s'affichent avec les données de test et la courbe N-1
- [ ] 3.2 Implémenter le changement de période (sélecteur mois) — vérification : changer de mois recalcule indicateurs et graphiques
- [ ] 3.3 Gérer le mois sans données : indicateurs à zéro, graphiques vides propres, sans message d'erreur — vérification : ouvrir `/kpi` sur un mois futur affiche des graphiques vides lisibles
- [ ] 3.4 Vérifier la lisibilité de l'écran sur iPhone — vérification : graphiques lisibles et changement de période possible sur écran étroit

## 4. Documentation

- [ ] 4.1 Documenter l'endpoint `/kpi/dashboard` (format `AAAA-MM`, structure de la réponse N et N-1, consommateurs futurs F11/F16) dans la doc technique du dépôt — vérification : les exemples documentés s'exécutent tels quels

## Workflow follow-up

- Fournir à Cécile les cas de tests F06 (CA du mois calculé depuis factures payées ; taux conversion = demandes acceptées / demandes reçues ; comparaison N vs N-1 OK ; période sans données → graphiques vides propres) avec données de test et résultat attendu ; elle vérifie les chiffres vs son Excel actuel.
- Recette signée par Cécile.
- `openspec archive change f06-module-kpi-dashboard`.
- Commit `feat: F06 module KPI tableau de bord (@F06)`.
