# Spec Delta — `socle-technique`

## Purpose

Fondations du cœur métier de Cécile Plessis Photographe : base de données SQLite unique et sécurisée (source de vérité pour compta, charges, KPI et demandes), API REST de base avec healthcheck, authentification JWT, conteneurisation Docker avec environnements séparés et sauvegardes automatiques.

## ADDED Requirements

### Requirement: Base de données de référence
Le système SHALL fournir une base SQLite initialisée automatiquement avec les 8 tables de référence (`clients`, `demandes`, `seances`, `factures`, `ecritures`, `comptes`, `oeuvres`, `kpis`), leurs colonnes et leurs clés étrangères conformes au schéma du cahier des charges (annexe A.1).

#### Scenario: Initialisation de la base
- **WHEN** l'application démarre sur une base inexistante
- **THEN** la base SQLite est créée avec les 8 tables et leurs contraintes (clés primaires, clés étrangères, valeurs autorisées des colonnes `type`/`statut`/`canal`/`categorie`)

#### Scenario: Intégrité référentielle
- **WHEN** une écriture tente de créer une demande rattachée à un `client_id` inexistant
- **THEN** la base rejette l'opération avec une erreur d'intégrité référentielle

### Requirement: Endpoint de santé
Le système SHALL exposer un endpoint `GET /health` non authentifié qui retourne l'état de l'application et sa version.

#### Scenario: Application saine
- **WHEN** une requête `GET /health` arrive sur une application démarrée
- **THEN** le système répond `200` avec un statut `ok` et le numéro de version de l'application

### Requirement: Authentification JWT
L'API SHALL exiger un token JWT valide sur tous les endpoints à l'exception de `/health` et de l'endpoint d'authentification. Les tokens expirés ou invalides MUST être rejetés avec une erreur `401`.

#### Scenario: Token valide
- **WHEN** une requête API présente un token JWT émis après authentification réussie de l'utilisatrice
- **THEN** la requête est traitée normalement

#### Scenario: Token absent, invalide ou expiré
- **WHEN** une requête API arrive sans token, avec un token invalide ou avec un token expiré
- **THEN** le système répond `401` sans divulguer de donnée métier

### Requirement: Conteneurisation et environnements
Le système SHALL être déployable via Docker Compose et fournir trois environnements isolés : dev (local, données de test), recette (données anonymisées) et prod (données réelles), conformément au cahier des charges (annexe A.7).

#### Scenario: Démarrage conteneurisé
- **WHEN** la commande de déploiement Docker Compose est exécutée avec la configuration d'un environnement donné
- **THEN** l'application démarre, répond au healthcheck et utilise la base de données de cet environnement

#### Scenario: Rollback
- **WHEN** un déploiement doit être annulé
- **THEN** la procédure documentée permet de revenir au tag précédent et de relancer l'application fonctionnelle

### Requirement: Sauvegardes automatiques
Le système SHALL sauvegarder automatiquement la base SQLite chaque nuit vers un stockage externe, avec une rétention de 30 jours glissants plus une copie mensuelle longue durée.

#### Scenario: Sauvegarde nocturne
- **WHEN** la tâche planifiée de sauvegarde s'exécute
- **THEN** une copie de la base est déposée sur le stockage externe, horodatée, sans interrompre le service

#### Scenario: Restauration
- **WHEN** une sauvegarde est restaurée sur un environnement vierge
- **THEN** la base restaurée contient les données au moment de la sauvegarde et l'application démarre dessus

### Requirement: Sécurité de bout en bout
Le système SHALL servir l'API en HTTPS en production, hasher les mots de passe et appliquer les exigences RGPD applicables aux données clients (droit à l'effacement, information des clients).

#### Scenario: Accès en production
- **WHEN** l'application est accédée en production via HTTP simple
- **THEN** la connexion est redirigée vers HTTPS

#### Scenario: Mots de passe
- **WHEN** un mot de passe est stocké
- **THEN** seul son hash est présent en base, jamais le mot de passe en clair
