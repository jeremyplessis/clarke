# Proposal — F01 : Socle technique + base de données sécurisée

> Change OpenSpec `f01-socle-technique-bdd` — Fonctionnalité **F01** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (bloquante pour tout le reste).

## Why

Le SI actuel de Cécile Plessis disperse ses données entre une douzaine d'outils non reliés ([état des lieux](../../../documentation/etat-des-lieux.md)). La piste C retenue par le [cahier des charges](../../../documentation/cahier-des-charges.md) repose sur un cœur métier sur mesure qui n'existe pas encore : avant de construire les modules (clients, demandes, factures, compta, KPI), il faut un socle technique sain — base de données unique, API REST sécurisée, déploiement reproductible. C'est la première brique de la Phase 1, sans dépendance.

## What Changes

- Création du projet `coeur-metier/` en **Python 3.13** (réutilisation du socle KPI existant), selon l'arborescence du cahier des charges (annexe A.6).
- Création de la base **SQLite** avec les **8 tables** du schéma de référence (annexe A.1) : `clients`, `demandes`, `seances`, `factures`, `ecritures`, `comptes`, `oeuvres`, `kpis`.
- Mise en place d'une **API REST** minimale avec endpoint de santé `GET /health`.
- **Authentification JWT** sur l'API (token émis après authentification de Cécile).
- **Conteneurisation Docker** et définition des environnements **dev / recette / prod** (annexe A.7).
- **Sauvegardes automatiques** de la base SQLite (backup quotidien + copie externe hebdomadaire, rétention 30 jours).

## Capabilities

### New Capabilities

- `socle-technique` : fondations techniques du cœur métier — base de données SQLite de référence, healthcheck API, authentification JWT, conteneurisation/environnements et sauvegardes automatiques.

### Modified Capabilities

- Aucune (premier change du projet).

## Impact

- **Nouveau code** : dépôt `coeur-metier/` complet (structure, `db/schema.sql`, `app/models.py`, `Dockerfile`, `docker-compose.yml`).
- **Impact aval** : toutes les fonctionnalités F02–F17 dépendent de ce socle (matrice de dépendances du calendrier).
- **Infrastructure** : serveur distinct des machines de Cécile (VPS ~8 €/mois ou serveur dédié domicile sous Linux) ; aucune modification de Fotostudio ni du site WordPress.
- **Sécurité** : HTTPS, mots de passe hashés, conformité RGPD posée dès le socle.
