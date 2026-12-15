# Design — F02 : Module clients (CRUD complet)

## Context

F01 a livré le socle : dépôt `coeur-metier/`, base SQLite conforme au schéma A.1 (table `clients` déjà créée et vide), API FastAPI sécurisée par JWT, environnements dev/recette/prod. Ce change ajoute le premier module métier : le référentiel clients, dont dépendront F03 (demandes), F04 (factures) et F15 (relance 1 an bébé, qui utilise `date_naissance`). Références : annexe A.1 (schéma `clients`), A.2 (endpoints `/clients`), A.3 (écran `/clients`), A.6 (arborescence — `app/routes/clients.py`, `app/schemas.py`, templates).

## Goals / Non-Goals

**Goals**
- CRUD complet sur `clients`, exploitable aussi bien depuis l'écran `/clients` que depuis le hub Activepieces (les flows F09 et suivants créeront/metteront à jour des clients via l'API).
- Validation stricte des entrées (`422` lisibles : champ en cause).
- Effacement RGPD cohérent : données personnelles supprimées, compta préservée.
- Recherche/filtres utilisables sur un volume croissant (saisonnalité forte, pics estivaux).

**Non-Goals**
- Aucune migration de l'historique Fotostudio vers le cœur (hors périmètre v1, feuille de route migration C→B).
- Pas de dédoublonnage automatique des fiches (une recherche préalable suffit au volume d'une micro-entreprise).
- Pas d'authentification spécifique : JWT de F01 réutilisé tel quel.

## Decisions

### Endpoints REST alignés sur l'annexe A.2
`GET /clients` (paginé, filtres `type`/`source`, recherche `q`), `POST /clients`, `GET /clients/{id}` (détail + historique), `PATCH /clients/{id}` (modification), `DELETE /clients/{id}` (effacement RGPD). `PATCH` plutôt que `PUT` pour tolérer les mises à jour partielles des flows du hub. **Alternative rejetée** : `PUT` intégral (force le hub à re-qualifier la fiche entière à chaque mise à jour).

### Validation via les schémas Pydantic
Les règles de validation (format email via `EmailStr`, énumérations `type`/`source` du schéma A.1, téléphone optionnel) sont centralisées dans `app/schemas.py` ; FastAPI retourne naturellement `422` avec le champ en erreur. **Alternative rejetée** : validation manuelle dans les routes (code dupliqué, messages incohérents).

### Effacement RGPD : anonymisation en cascade
La suppression directe d'un client ayant des demandes/factures violerait la clé étrangère ; supprimer les factures/écritures violerait l'obligation légale de conservation comptable. Décision : `DELETE /clients/{id}` efface la fiche ET remplace les données personnelles des lignes rattachées (demandes : `contenu_message` purgé) ; les factures sont détachées (`client_id` anonymisé, ex. client « RGPD-effacé ») et leurs écritures restent intactes. **Alternatives rejetées** : refuser la suppression si données rattachées (ne répond pas au droit à l'effacement) ; suppression en cascade totale (perte comptable illégale).

### Recherche par `LIKE` insensible à la casse
Le volume d'une micro-entreprise rend superflu un index full-text. La recherche sur nom/prénom se fait en `LIKE` insensible à la casse (SQLite `COLLATE NOCASE`). **Alternative rejetée** : FTS5 SQLite (complexité injustifiée à ce stade, réversible plus tard sans changer les specs).

### Écran `/clients` en HTML servi par le cœur
Liste + filtres + recherche + modales de création/modification, conformes à l'annexe A.3, en web responsive (Mac + iPhone). Un seul template réutilise les mêmes endpoints API que le hub — pas de logique dupliquée.

## Risks / Trade-offs

- [Fiche supprimée par erreur alors que des demandes actives sont en cours] → Confirmation explicite avant suppression, message indiquant le nombre de données rattachées.
- [Désyncronisation cœur ↔ Fotostudio (fiche modifiée d'un côté)] → Le cœur est la source de vérité pour le référentiel client ; les flows du hub (F09) mettront à jour via l'API — jamais de double référence.
- [Recherche lente quand le fichier clients dépasse quelques milliers de lignes] → Index SQLite sur `nom`, `prenom`, `type`, `source` ; FTS5 documenté comme évolution possible.

## Migration Plan

1. Déployer en dev, créer les 5 clients fictifs de recette, jouer les cas de tests du calendrier (création, recherche, modification, suppression, email invalide).
2. Aucune donnée existante à migrer : la table `clients` livrée par F01 est vide ; aucun outil existant n'est impacté.
3. Rollback : revenir au tag précédent ; la base ne contient aucune structure nouvelle (aucune migration de schéma requise par ce change).

## Open Questions

- Format de téléphone normalisé (français seul ou international E.164) : décidable à l'implémentation sans changer les specs (le champ est aujourd'hui du texte libre).
