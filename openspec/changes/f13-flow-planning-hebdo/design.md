# Design — F13 : Flow F3, planning hebdomadaire auto

## Context

Le hub Activepieces est déployé et connecté à Fotostudio via son connecteur MCP (F07), et le tableau de bord unifié (F11) affiche déjà les prochains RDV Fotostudio. Ce change automatise le moment métier « Tâches récurrentes et planifiées » ([fiche L](../../../documentation/fiches-cas-utilisation/fiche-l.md)) : aujourd'hui, le planning est tenu à la main (papier + Fotostudio + Google Agenda) et le risque d'oubli de RDV est le principal point de douleur. Références du cahier des charges : flow F3 (annexe A.4), écran `/planning` (annexe A.3), schéma BDD (annexe A.1), arborescence (annexe A.6).

## Goals / Non-Goals

**Goals**
- Un planning de la semaine suivante généré tout seul chaque dimanche 20h (critère de recette Phase 3 : 4 semaines consécutives OK).
- Le planning rassemble RDV Fotostudio + tâches récurrentes, avec pré-cochage des actions parties seules.
- Notification double : dans l'application + mail récapitulatif.
- Un écran `/planning` où Cécile coche/décoche ses tâches, persistant, utilisable sur Mac et iPhone.

**Non-Goals**
- Pas de refonte de l'agenda : Fotostudio et Google Agenda restent les sources des RDV ; le cœur n'acquiert pas la gestion de réservations (hors périmètre v1).
- Pas d'alerte iPhone < 1h avant RDV : c'est le flow F5, traité dans F14.
- Pas de génération de planning pour des semaines passées ni d'historique complexe : on conserve les plannings générés, sans rétro-planning.

## Decisions

### Flow F3 dans Activepieces, cœur métier comme stockage
Le cron et l'orchestration vivent dans Activepieces (flow `planning-hebdo`, annexe A.4), qui appelle l'API du cœur métier pour persisté le planning. **Alternative rejetée** : cron interne au cœur (cette logique appartient au hub, exigence transverse « tâches planifiées confiées au hub »).

### Nouvelles tables `plannings` et `taches_planning`
Le schéma de référence (annexe A.1) ne couvre pas le planning. On ajoute une migration : `plannings` (une ligne par semaine, identifiée par son lundi ISO) et `taches_planning` (libellé, type `rdv | recurrente | manuelle`, date/heure, lien optionnel vers `seances`/`clients`, état `faite` booléen, source `fotostudio | recurrente | manuelle`). L'unicité par (semaine, libellé, date) rend la régénération idempotente (pas de doublon). **Alternative rejetée** : fichier de config sans persistance (impossible de cocher durablement ni de consulter depuis deux appareils).

### Tâches récurrentes définies en données, pas en code
Les tâches récurrentes de Cécile sont saisies via l'écran `/planning` (ou une table de définition `taches_recurrentes` : libellé, périodicité) et versionnées en base ; le flow les lit à chaque génération. **Alternative rejetée** : liste codée en dur dans le flow (impossible à faire évoluer sans redéployer).

### Pré-cochage dérivé de l'état des systèmes
Une tâche liée à une action déjà automatisée (ex. mail de confirmation envoyé par Fotostudio/flow existant) est créée avec `faite = vrai` lorsque le flow constate l'action déjà partie ; sinon elle est laissée à cocher. Cela matérialise le besoin de la fiche L : « les tâches déjà cochées quand elles partent seules ».

### Notifications : appli + mail
Notification enregistrée dans le cœur (réutilisée par le tableau de bord F11, zone « alertes du jour ») + mail récapitulatif envoyé par le hub via le connecteur Gmail/Fotostudio déjà en place. **Alternative rejetée** : push iPhone (réservé aux alertes RDV < 1h, F14, pour éviter la fatigue de notification).

### RDV Fotostudio lus via le connecteur MCP
Même source que le tableau de bord F11 (prochains RDV) : lecture via le connecteur MCP Fotostudio, exports CSV/webhooks en secours (mitigation du risque « connecteurs à maintenir » du cahier des charges). En cas d'indisponibilité, le flow ne ment pas : il signale l'incident et ne génère qu'un planning partiel si aucun n'existe.

## Risks / Trade-offs

- [RDV ajouté dans Fotostudio après le dimanche 20h n'apparaît pas dans le planning] → Le planning est régénérable/idempotent ; un rafraîchissement manuel depuis `/planning` met à jour la semaine ; les alertes < 1h (F14) restent la sécurité de dernier recours.
- [Connecteur MCP Fotostudio indisponible le dimanche] → Échec propre signalé à Cécile + planning partiel sans écraser l'existant ; secours CSV/webhooks documenté.
- [Dérive entre planning et agenda Fotostudio] → Fotostudio reste la source de vérité des RDV ; le planning est une vue de travail, jamais l'inverse.
- [Schéma étendu hors annexe A.1] → Migration versionnée (`db/migrations/`), réversible, documentée dans la doc technique.

## Migration Plan

1. Ajouter la migration SQLite (tables `plannings`, `taches_planning`, définition des tâches récurrentes) et la déployer en dev puis recette — aucune donnée existante n'est modifiée.
2. Créer le flow F3 dans Activepieces (cron dimanche 20h) et l'écran `/planning` ; tester sur 4 dimanches consécutifs en recette (critère CdC).
3. Mise en prod après recette Cécile ; aucun outil existant (Fotostudio, site, Google Agenda) n'est modifié.

## Open Questions

- Liste initiale exacte des tâches récurrentes de Cécile (libellés, périodicité) : à saisir avec elle lors de l'implémentation, sans impact sur les specs (le comportement — tâches récurrentes présentes et cochables — reste identique).
