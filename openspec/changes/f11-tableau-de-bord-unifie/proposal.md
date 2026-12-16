# Proposal — F11 : Écran tableau de bord unifié

> Change OpenSpec `f11-tableau-de-bord-unifie` — Fonctionnalité **F11** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **C** ([fiche K](../../../documentation/fiches-cas-utilisation/fiche-k.md) : moment métier « Pilotage et KPI »).

## Why

Cécile pilote aujourd'hui en éparpillant ses consultations entre Excel, l'outil KPI et Fotostudio (fiche K : « les chiffres sont éparpillés dans plusieurs outils… je ne sais pas toujours quoi regarder »). Les KPI existent (F06), les demandes arrivent automatiquement (F09) et Fotostudio expose ses RDV via le hub (F07) : il ne manque que l'écran d'accueil du cœur métier qui réunit tout au même endroit (annexe A.3, écran `/`). Dépendances : **F06** (KPI), **F09** (demandes saisies automatiquement).

## What Changes

- Création de l'**écran `/` du cœur métier** (tableau de bord unifié, annexe A.3), première page ouverte par Cécile.
- Affichage des **KPI du mois en cours** (CA, nombre de demandes, taux de conversion — issus de F06).
- Affichage des **alertes du jour**, cliquables pour accéder au détail concerné.
- Affichage des **prochains RDV Fotostudio** (récupérés via le connecteur MCP du hub).
- Affichage des **demandes en attente de réponse** (statuts « recue » / « qualifiee » du pipeline).
- Comportement propre en cas de **données absentes** (période sans données, Fotostudio injoignable) et chargement rapide.

## Capabilities

### New Capabilities

- `tableau-de-bord` : écran d'accueil unifié du cœur métier réunissant en un seul endroit les KPI du mois, les alertes du jour, les prochains RDV Fotostudio et les demandes en attente — chaque information étant cliquable vers son détail.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : template HTML de l'écran `/` dans `coeur-metier/` (`app/templates/`), appels aux services/API internes (KPI de F06, demandes de F03) et au connecteur MCP Fotostudio via le hub pour les RDV.
- **Cœur métier** : page d'accueil jusqu'ici minimale (F01) remplacée par le tableau de bord ; aucune modification des modules F02–F06.
- **Hub/Fotostudio** : consultation en lecture des RDV via MCP (aucune écriture).
- **Impact aval** : socle des tâches planifiées F13 (planning hebdo) et F14 (alertes RDV).
- **Compatibilité** : web responsive, utilisable Mac et iPhone (exigence transverse).
