# Tasks — F05 : Module comptabilité : calcul URSSAF + charges

## 1. Paramètres et filtrage

- [ ] 1.1 Ajouter les paramètres de configuration (taux URSSAF, pourcentage de charges à mettre de côté) avec valeurs par défaut documentées — vérification : modifier la configuration change les calculs sans redéploiement de code
- [ ] 1.2 Implémenter `GET /compta/ecritures` filtrable par période (mois ou trimestre `AAAA-Tn`) et catégorie (`vente | achat | charge | banque`), filtres combinables — vérification : test automatisé — les filtres combinés ne retournent que les écritures correspondantes ; format de trimestre invalide → `422`

## 2. Calculs URSSAF et charges

- [ ] 2.1 Implémenter le calcul du CA encaissé du trimestre (écritures `vente` créditant `7xx`) et le montant URSSAF correspondant dans `app/services/compta_service.py` — vérification : test automatisé avec taux factice — montant = taux × CA ; trimestre sans données → `0`
- [ ] 2.2 Implémenter `GET /compta/urssaf?trimestre=AAAA-Tn` avec `montant_a_declarer` et `detail_par_categorie` (regroupement par type de facture d'origine) — vérification : test automatisé — la somme du détail × taux = montant à déclarer
- [ ] 2.3 Implémenter le calcul des charges à mettre de côté sur les encaissements de la période — vérification : test automatisé — montant affiché = pourcentage configuré × encaissements de la période
- [ ] 2.4 Écrire `tests/test_compta_urssaf.py` reprenant les cas du calendrier (calcul sur un trimestre passé, trimestre sans données → 0, filtre par catégorie) — vérification : `pytest tests/test_compta_urssaf.py` passe

## 3. Écran /compta et export CSV

- [ ] 3.1 Créer l'écran `/compta` : écritures du mois, solde du compte `512`, charges à mettre de côté, montant URSSAF du trimestre en cours — vérification : les chiffres affichés correspondent aux données de test en base
- [ ] 3.2 Ajouter les filtres période/catégorie sur l'écran et l'export CSV des écritures filtrées (RFC 4180, ouvrable dans Numbers/Excel) — vérification : l'export d'une période filtrée s'ouvre dans un tableur avec exactement les lignes filtrées et une en-tête correcte
- [ ] 3.3 Vérifier la lisibilité de l'écran sur iPhone — vérification : filtres et export utilisables sur écran étroit

## 4. Documentation

- [ ] 4.1 Documenter les endpoints `/compta/urssaf` et `/compta/ecritures`, l'export CSV et les paramètres de taux dans la doc technique du dépôt — vérification : les exemples documentés s'exécutent tels quels

## Workflow follow-up

- Fournir à Cécile les cas de tests F05 (calcul URSSAF sur un trimestre passé → comparaison avec son calcul manuel ; export CSV → fichier valide ; filtre par catégorie → OK ; trimestre sans données → montant 0) avec données de test et résultat attendu ; elle compare avec son calcul manuel sur T3 2026 — critère de recette Phase 1 du cahier des charges.
- Recette signée par Cécile.
- `openspec archive change f05-module-compta-urssaf`.
- Commit `feat: F05 module compta URSSAF (@F05)`.
