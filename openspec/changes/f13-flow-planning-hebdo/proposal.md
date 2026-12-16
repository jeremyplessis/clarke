# Proposal — F13 : Flow F3, planning hebdomadaire auto

> Change OpenSpec `f13-flow-planning-hebdo` — Fonctionnalité **F13** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **C** (fiche L). Première fonctionnalité de la Phase 3 (tâches planifiées).

## Why

Aujourd'hui, Cécile dresse son planning chaque semaine à la main : agenda papier, tâches cochées dans Fotostudio, RDV téléphoniques saisis manuellement dans Google Agenda ([fiche L](../../../documentation/fiches-cas-utilisation/fiche-l.md)). Le risque principal est l'oubli — « je rate des rendez-vous » — coûteux en crédibilité. Le hub Activepieces est désormais déployé et connecté à Fotostudio (F07), et le tableau de bord unifié (F11) affiche déjà les prochains RDV : il ne manque plus que la génération automatique du planning de la semaine et sa notification. Le cahier des charges fait de cette automatisation un critère de recette de la Phase 3 (« vérification sur 4 semaines consécutives », [annexe A.4 flow F3](../../../documentation/cahier-des-charges.md)).

## What Changes

- Nouveau flow Activepieces **F3 `planning-hebdo`** : cron chaque **dimanche à 20h**, récupération des RDV Fotostudio de la semaine suivante (via connecteur MCP) + des tâches récurrentes → génération du planning de la semaine → notification de Cécile dans l'application **et** par mail récapitulatif.
- Nouvel **écran `/planning`** dans le cœur métier : planning hebdomadaire auto-généré, tâches cochables/décochables, ajout de tâches manuelles (annexe A.3).
- **Pré-cochage** dans le planning des actions parties seules (ex. mail de confirmation envoyé automatiquement).
- Persistance du planning généré et de l'état (coché/décoché) des tâches, consultable depuis l'application sur Mac et iPhone.

## Capabilities

### New Capabilities

- `planning-hebdo` : génération automatique du planning de la semaine (RDV Fotostudio + tâches récurrentes, pré-cochage des actions automatiques), notification applie + mail, et écran `/planning` avec tâches cochables et tâches manuelles.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : flow F3 exporté dans `hub/flows/`, routes/écran planning dans le cœur métier (`app/routes/planning.py`, `app/templates/planning.html`), extension du schéma SQLite pour les plannings et tâches.
- **Dépendances** : F07 (hub Activepieces + connecteur MCP Fotostudio) et F11 (tableau de bord unifié, prochains RDV Fotostudio) — voir la [matrice de dépendances](../../../documentation/calendrier-implementation.md).
- **Systèmes externes** : Fotostudio en lecture seule (RDV de la semaine suivante) ; aucune modification de Fotostudio ni du site WordPress.
- **Impact aval** : F14 (alertes RDV < 1h) s'appuie sur la même source de RDV et dépend de ce change.
