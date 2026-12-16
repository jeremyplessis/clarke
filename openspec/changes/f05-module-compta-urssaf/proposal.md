# Proposal — F05 : Module comptabilité : calcul URSSAF + charges

> Change OpenSpec `f05-module-compta-urssaf` — Fonctionnalité **F05** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **C** (fiches H, D). Dépend de **F04** (factures + écritures).

## Why

Quatre fois par an, la déclaration URSSAF impose à Cécile de surligner des lignes dans son Excel de cotisations, refaire la somme à la main et reporter le montant dans un carnet — avec le risque de se tromper dans les montants déclarés ([fiche H](../../../documentation/fiches-cas-utilisation/fiche-h.md)). Dès que les écritures existent dans le cœur ([F04](../f04-module-factures-ecritures/)), ce montant peut se calculer tout seul depuis les données réelles : c'est le deuxième critère de recette Phase 1 du [cahier des charges](../../../documentation/cahier-des-charges.md) (comparaison avec le calcul manuel sur un trimestre passé). Ce change donne aussi à Cécile une vision continue de ses charges à mettre de côté, aujourd'hui dispersées dans Excel.

## What Changes

- Endpoint `GET /compta/urssaf?trimestre=AAAA-Tn` : calcul automatique du montant à déclarer depuis les écritures du trimestre, avec détail par catégorie (annexe A.2).
- Calcul automatique des **charges à mettre de côté** à partir des encaissements.
- Endpoint `GET /compta/ecritures` : écritures filtrables par période et catégorie (`vente | achat | charge | banque`).
- **Export CSV** des écritures filtrées.
- Écran `/compta` : écritures du mois, solde banque, charges à prévoir, filtres par période/catégorie, export CSV (annexe A.3).
- Taux applicables paramétrables (cotisations micro-entreprise « prestations artisanales »), jamais codés en dur.

## Capabilities

### New Capabilities

- `comptabilite` : pilotage comptable du cœur métier — calcul du montant URSSAF trimestriel depuis les écritures, estimation des charges à mettre de côté, consultation filtrable des écritures avec solde de banque et export CSV depuis l'écran `/compta`.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/compta.py`, calculs dans `app/services/compta_service.py` (étendu), écran `/compta`, tests.
- **API** : endpoints `/compta/urssaf` et `/compta/ecritures` (annexe A.2), protégés par le JWT de F01.
- **Dépendances** : F04 (les écritures `banque`/`vente` générées aux paiements sont la matière du calcul) ; le flow F6 récap KPI (F16) réutilisera `/compta`.
- **Non impacté** : Fotostudio et le site WordPress restent inchangés ; la déclaration sur le site URSSAF reste manuelle (le montant à déclarer est fourni, pas poussé).
