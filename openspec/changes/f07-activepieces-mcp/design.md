# Design — F07 : Déploiement Activepieces + connexion MCP

## Context

La piste C (cahier des charges) fait du hub d'automatisation l'orchestrateur reliant site WordPress, Fotostudio, cœur métier et agent IA. Le socle technique existe (F01 : serveur, Docker, HTTPS, JWT). Références : annexe A.4 (flows), A.6 (`hub/`), A.7 (environnements). Ce change ne construit aucun flow métier — il pose le hub et ses connexions.

## Goals / Non-Goals

**Goals**
- Activepieces auto-hébergé, démarrable par `docker compose up -d` dans `hub/`, accessible en HTTPS authentifié.
- Connecteurs MCP Fotostudio et site WordPress testés et opérationnels (lecture).
- Le hub peut s'authentifier auprès de l'API du cœur métier (jeton JWT en variable d'environnement).
- Secrets hors du dépôt ; erreurs de connexion tracées et compréhensibles.

**Non-Goals**
- Aucun flow métier (F1–F7) : F09, F10, F13–F16.
- Aucune modification de Fotostudio ou du site WordPress (connexion via leurs connecteurs MCP existants).
- Pas d'agent IA (F08).

## Decisions

### Activepieces auto-hébergé (MIT) en Docker Compose
Retenu par le cahier des charges : libre, gratuit, support MCP natif, 100 % auto-hébergeable. Déploiement dans `hub/docker-compose.yml` (annexe A.6) sur le serveur déjà provisionné par F01, base de données interne d'Activepieces persistée sur volume Docker. **Alternative rejetée** : n8n (licence moins permissive sur certains usages) ou Zapier/Make (SaaS payants, contraire à l'exigence open source/gratuit).

### Connecteurs MCP natifs plutôt qu'exports CSV
Fotostudio et le site WordPress exposent des connecteurs MCP ; le hub s'y branche directement (cahier des charges §6 et §7). Les exports CSV / webhooks restent le plan de secours documenté en cas d'indisponibilité d'un connecteur — ce mécanisme de secours ne sera développé que si nécessaire. **Alternative rejetée** : parsing d'exports CSV dès le départ (plus fragile, moins temps réel).

### Secrets en variables d'environnement
Clés d'API Fotostudio/WordPress, jeton JWT du cœur, secrets internes Activepieces : injectés via un fichier `.env` non versionné, documenté par `.env.example`. Cohérent avec le choix de F01. **Alternative rejetée** : coffre-fort de secrets dédié (surdimensionné pour une micro-entreprise).

### HTTPS + authentification au niveau du hub
Terminaison TLS sur le reverse proxy déjà en place (F01), redirection HTTP→HTTPS. L'interface Activepieces reste protégée par ses propres comptes, créés lors du déploiement.

## Risks / Trade-offs

- [Connecteurs MCP Fotostudio/WordPress à maintenir face aux évolutions des SaaS] → Plan de secours CSV/webhooks documenté ; test de connexion rejouable à chaque mise à jour (cas de tests F07).
- [Indisponibilité du hub = toutes les automatisations s'arrêtent] → Déploiement Docker avec redémarrage automatique (`restart: unless-stopped`), healthcheck, volumes persistants sauvegardés avec le hub (sauvegardes F01).
- [Mise à jour majeure d'Activepieces avec breaking changes] → Version épinglée dans `docker-compose.yml` ; montée de version testée en recette avant prod.
- [Secrets qui fuient par une config copiée-collée] → Relecture : aucun secret dans les exports de flow versionnés ; `.env.example` seul fichier de référence commité.

## Migration Plan

1. Déployer le hub en recette (`docker compose up -d`), configurer HTTPS et comptes.
2. Connecter et tester les connecteurs MCP en recette, puis répliquer la configuration en prod.
3. Aucune donnée métier migrée : le hub démarre vide, les flows arrivent avec F09/F10.
4. Rollback : arrêt du conteneur hub ; aucun autre service n'est impacté.
