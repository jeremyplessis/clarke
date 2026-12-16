# Proposal — F06 : Module KPI : tableau de bord

> Change OpenSpec `f06-module-kpi-dashboard` — Fonctionnalité **F06** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **C** (fiche K). Dépend de **F03** (module demandes) et **F04** (factures + écritures).

## Why

Pour savoir si ça va, Cécile ouvre son Excel de suivi, puis son outil KPI, puis Fotostudio — des chiffres éparpillés qu'elle ne sait pas toujours interpréter ([fiche K](../../../documentation/fiches-cas-utilisation/fiche-k.md)). Avec les demandes ([F03](../f03-module-demandes/)) et les paiements ([F04](../f04-module-factures-ecritures/)) désormais enregistrés dans le cœur, ce change regroupe tous les chiffres en un seul endroit et les compare automatiquement à l'année précédente — la question « est-ce que je fais plus de demandes qu'en 2025 ? » doit avoir une réponse immédiate. C'est aussi la brique qui alimentera le tableau de bord unifié (F11) et le récap hebdo IA (F16).

## What Changes

- Table `kpis` (annexe A.1) **alimentée automatiquement** à chaque facture payée et à chaque demande enregistrée : CA, nombre de demandes, nombre de séances, nouveaux clients, taux de conversion.
- Endpoint `GET /kpi/dashboard?periode=AAAA-MM` retournant tous les indicateurs du mois, avec la comparaison à la même période de l'année précédente (annexe A.2).
- Écran `/kpi` : graphiques CA mensuel, nombre de demandes, taux de conversion, comparaison N vs N-1 (Chart.js côté client), avec changement de période (annexe A.3).
- Comportement propre sur période sans données : indicateurs à zéro, graphiques vides lisibles.

## Capabilities

### New Capabilities

- `kpi` : pilotage du cœur métier — indicateurs mensuels consolidés (CA, demandes, conversion, nouveaux clients) alimentés automatiquement depuis les factures et demandes, restitués avec comparaison N-1 sur l'écran `/kpi`.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/kpi.py`, `app/services/kpi_service.py`, écran `/kpi` (templates + Chart.js), tests.
- **API** : endpoint `/kpi/dashboard` (annexe A.2), protégé par le JWT de F01 ; consommé aussi par F11 (tableau de bord unifié) et F16 (récap hebdo IA).
- **Dépendances** : F03 (demandes pour le volume et le taux de conversion), F04 (factures payées pour le CA).
- **Non impacté** : l'outil KPI existant de Cécile reste la référence de comparaison pendant la recette ; Fotostudio et le site WordPress inchangés.
