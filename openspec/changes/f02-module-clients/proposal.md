# Proposal — F02 : Module clients (CRUD complet)

> Change OpenSpec `f02-module-clients` — Fonctionnalité **F02** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S**. Dépend de **F01** (socle technique + base de données sécurisée).

## Why

Aujourd'hui, les coordonnées clients de Cécile sont éparpillées entre Fotostudio, Gmail et l'outil KPI, sans référentiel unique ([fiche B](../../../documentation/fiches-cas-utilisation/fiche-b.md), [fiche C](../../../documentation/fiches-cas-utilisation/fiche-c.md)). Le cœur métier posé par [F01](../f01-socle-technique-bdd/) fournit la base SQLite et l'API sécurisée mais aucune donnée métier : le référentiel clients est la première brique indispensable, car les demandes (F03), factures (F04) et relances fidélisation (F15) s'y rattachent toutes. Sans lui, impossible de tracer l'historique d'un client ni d'honorer le droit RGPD à l'effacement.

## What Changes

- CRUD complet sur la table `clients` : création, consultation (détail avec historique), modification, suppression — champs : nom, prénom, email, téléphone, type, source, date_naissance, notes (annexe A.1 du [cahier des charges](../../../documentation/cahier-des-charges.md)).
- Endpoints API REST `GET /clients` (liste paginée), `POST /clients`, `GET /clients/{id}` (détail + historique demandes/séances/factures), plus modification et suppression (annexe A.2).
- Validation des données : email au format valide (erreur `422` sinon), valeurs autorisées pour `type` et `source`.
- Écran `/clients` : liste filtrable (nom, type, source) avec recherche plein texte, action « + Nouveau client », consultation et modification d'une fiche (annexe A.3).
- Droit RGPD à l'effacement : suppression d'un client avec traitement explicite de ses données rattachées.

## Capabilities

### New Capabilities

- `clients` : référentiel clients du cœur métier — CRUD sur la table `clients`, recherche et filtres, fiche détaillée avec historique, validation des données et droit RGPD à l'effacement.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/clients.py`, schémas de validation dédiés dans `app/schemas.py`, templates HTML de l'écran `/clients`, tests.
- **API** : ajout des endpoints `/clients` sous la base URL de l'annexe A.2, protégés par le JWT posé en F01.
- **Dépendances** : F01 (socle technique, table `clients` du schéma A.1). Conditions les modules F03, F04 et F15 qui rattacheront leurs données à un client.
- **Non impacté** : Fotostudio et le site WordPress restent inchangés ; aucune donnée client existante n'est migrée dans ce change.
