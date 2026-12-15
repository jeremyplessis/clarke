# Design — F01 : Socle technique + base de données sécurisée

## Context

Le [cahier des charges](../../../documentation/cahier-des-charges.md) (piste C — architecture mixte) fait du cœur métier sur mesure la source de vérité pour compta, charges, KPI et demandes. Ce change pose les fondations : tout ce qui existe aujourd'hui est un outil KPI Python existant (socle à réutiliser) — rien n'est encore déployé ni structuré en dépôt. Références : annexe A.1 (schéma BDD), A.2 (API REST), A.6 (arborescence), A.7 (environnements).

## Goals / Non-Goals

**Goals**
- Un dépôt `coeur-metier/` reproductible : `docker-compose up -d` démarre une application saine.
- Une base SQLite unique, conforme au schéma A.1, prête à recevoir les modules F02–F06.
- Une API sécurisée (JWT + HTTPS) avec healthcheck exploitable par la supervision.
- Des sauvegardes automatiques restaurables.

**Non-Goals**
- Aucune logique métier (clients, demandes, factures…) : c'est l'objet des changes F02 à F06.
- Pas de hub Activepieces ni d'agent IA (F07–F08).
- Pas d'écran utilisateur autre qu'une page minimale prouvant que l'app répond.

## Decisions

### Python 3.13 + socle KPI existant
Le cahier des charges impose de réutiliser l'outil KPI existant plutôt que de réécrire. **Alternative rejetée** : repartir de zéro sur un autre framework (coût inutile, exigence « rester sobre »).

### SQLite en base unique
Fichier unique, sauvegardable par copie, suffisant pour une micro-entreprise (annexe A.1). Schéma posé dans `db/schema.sql` avec scripts de migration versionnés (`db/migrations/`). **Alternative rejetée** : PostgreSQL (administration plus lourde sans besoin identifié).

### API REST FastAPI
Le socle existant est Python ; FastAPI fournit validation Pydantic (`app/schemas.py`), OpenAPI automatique et typage. L'API suit la base URL `https://coeur.cecileplessis.com/api/v1` (annexe A.2). **Alternative rejetée** : Flask (moins de validation et de doc automatiques).

### Authentification JWT
Token émis après authentification de Cécile, exigé sur tous les endpoints sauf `/health` (annexe A.2). Les flows Activepieces (F09, F10) utiliseront le même mécanisme. Mots de passe hashés (bcrypt ou équivalent).

### Docker Compose multi-environnements
Un `docker-compose.yml` + variables d'environnement par contexte (annexe A.7) : dev (`localhost:8000`), recette (`recette.cecileplessis.com`, copie anonymisée), prod (`coeur.cecileplessis.com`). Rollback documenté : `docker-compose down && git checkout <tag> && docker-compose up -d`.

### Sauvegardes via cron + rclone
Copie nocturne de la base vers stockage externe, rétention 30 jours glissants + 1 copie mensuelle longue durée (annexe A.7). **Alternative rejetée** : solution SaaS de sauvegarde payante (exigence open source/gratuit).

## Risks / Trade-offs

- [SQLite moins robuste qu'un serveur BDD en écriture concurrente] → Charge d'une micro-entreprise très en dessous du seuil ; migration possible documentée.
- [Connecteurs et secrets mal sécurisés] → Secrets en variables d'environnement, jamais commités ; `.env.example` documenté.
- [Schéma A.1 à faire évoluer par la suite] → Scripts de migration versionnés dès le départ.
- [Restauration jamais testée = sauvegarde inutile] → Test de restauration inclus dans les cas de tests et le runbook.

## Migration Plan

1. Créer le dépôt `coeur-metier/` et poser la structure A.6.
2. Déployer en dev, puis recette, puis prod — aucun outil existant n'est impacté (aucune donnée migrée dans ce change).
3. Rollback : arrêt du conteneur et retour au tag précédent ; la base SQLite d'origine reste intacts.

## Open Questions

- Choix exact du stockage externe de sauvegarde (disque NAS, S3-compatible… ) : décidable lors de l'implémentation sans changer les specs (le comportement — copie nocturne restaurable — reste identique).
