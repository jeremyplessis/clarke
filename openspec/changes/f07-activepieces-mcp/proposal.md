# Proposal — F07 : Déploiement Activepieces + connexion MCP

> Change OpenSpec `f07-activepieces-mcp` — Fonctionnalité **F07** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (bloquante pour toute la Phase 2).

## Why

La piste C du [cahier des charges](../../../documentation/cahier-des-charges.md) repose sur un hub d'automatisation qui relie le site WordPress, Fotostudio, le cœur métier et l'agent IA : ce hub n'existe pas encore. Sans lui, aucune automatisation n'est possible (flows F1–F7 des fiches C, D, K, L, I). Activepieces (licence MIT, gratuit, auto-hébergeable, support MCP natif) est la brique retenue ; ce change la déploie et connecte les deux outils externes conservés. Dépendance : **F01** (le hub s'appuie sur le socle technique et l'infrastructure serveur posés par F01).

## What Changes

- Déploiement d'**Activepieces auto-hébergé** via Docker (`hub/docker-compose.yml`, arborescence A.6) sur le serveur du projet (VPS ou serveur dédié domicile).
- Exposition de l'interface Activepieces en **HTTPS** avec authentification.
- Connexion du connecteur **MCP Fotostudio** (réservations, contrats, factures, galeries) et test de réponse.
- Connexion du connecteur **MCP site WordPress** (contenus) et test de réponse.
- Dépôt du **jeton JWT du hub** pour appeler l'API du cœur métier, tous les secrets en **variables d'environnement** (jamais commités).
- Gestion des erreurs propre : token invalide → message d'erreur explicite côté Activepieces, sans crash.

## Capabilities

### New Capabilities

- `hub-automatisation` : hub Activepieces auto-hébergé en Docker — accessibilité HTTPS authentifiée, connecteurs MCP Fotostudio et site WordPress opérationnels, secrets en variables d'environnement, erreurs de connexion traitées proprement.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `hub/docker-compose.yml`, configuration Activepieces, documentation de déploiement du hub.
- **Infrastructure** : un service conteneurisé supplémentaire sur le serveur déjà mis en place en F01 ; aucun impact sur les postes de Cécile (accès navigateur Mac/iPhone).
- **Outils externes** : aucun changement dans Fotostudio ni dans le site WordPress — connexion en lecture/commande via leurs connecteurs MCP respectifs.
- **Impact aval** : débloque F08 (agent IA), F09 (flow F1), F10 (flow F2) et les tâches planifiées F13–F16.
- **Sécurité** : secrets (clés d'API, token JWT cœur) en variables d'environnement ; HTTPS obligatoire.
