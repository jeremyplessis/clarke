# Proposal — F14 : Flow F5, alertes RDV sur iPhone

> Change OpenSpec `f14-flow-alertes-rdv` — Fonctionnalité **F14** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **C** (fiche L). Phase 3 (tâches planifiées).

## Why

Le risque n°1 du moment métier « Tâches récurrentes et planifiées » est l'oubli : « je rate des rendez-vous » ([fiche L](../../../documentation/fiches-cas-utilisation/fiche-l.md)) — aujourd'hui, c'est une notification Google Agenda qui la sauve parfois. Le planning hebdomadaire généré le dimanche (F13) couvre la vue d'ensemble, mais il ne prévient pas dans l'instant : il manque une alerte iPhone moins d'une heure avant chaque RDV. Le hub Activepieces est déjà connecté à Fotostudio (F07) et les prochains RDV sont déjà consultables (F11) : il ne reste qu'à ajouter la brique de notification push temps réel ([flow F5, annexe A.4](../../../documentation/cahier-des-charges.md)).

## What Changes

- Nouveau flow Activepieces **F5 `alerte-rdv`** : cron **toutes les 15 minutes**, recherche des RDV Fotostudio commençant dans moins d'une heure → **push notification sur l'iPhone de Cécile**.
- Intégration d'un service de push iPhone **open source/gratuit** (type ntfy auto-hébergé, ou Pushover en équivalent).
- **Déduplication** : au plus une notification par RDV, même si plusieurs exécutions du cron le détectent.
- Contenu de la notification : type de séance, heure, lieu et client du RDV à venir.

## Capabilities

### New Capabilities

- `alertes-rdv` : détection automatique des RDV Fotostudio imminents (moins d'une heure) et envoi d'une notification push iPhone unique par RDV, avec les informations essentielles du RDV.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : flow F5 exporté dans `hub/flows/`, mécanisme de déduplication des notifications dans le cœur métier, configuration du service push (variables d'environnement).
- **Dépendances** : F07 (hub + connecteur MCP Fotostudio), F11 (prochains RDV) et F13 (même source de RDV, planifié juste avant — matrice de dépendances du calendrier).
- **Systèmes externes** : Fotostudio en lecture seule ; nouveau service de push (auto-hébergé, écosystème Apple conservé — aucune application native iOS à développer).
- **Impact aval** : F17 (recette globale) rejouera les cas d'alertes RDV.
