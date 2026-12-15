# Spec Delta — `documentation-livrable`

## Purpose
Documentation finale du SI de Cécile Plessis Photographe, livrée et versionnée dans le dépôt à la clôture du projet : manuel utilisateur, documentation technique, cahier de recette signé et documentation des prompts et outils de l'agent IA, chacun disponible en Markdown et/ou HTML selon le cahier des charges.

## ADDED Requirements

### Requirement: Manuel utilisateur
Le système de documentation SHALL fournir un manuel utilisateur pour Cécile décrivant l'usage quotidien du cœur métier, disponible en Markdown et en HTML, couvrant tous les écrans et parcours du cahier des charges (annexe A.3).

#### Scenario: Manuel consultable sans outil technique
- **WHEN** Cécile ouvre le manuel utilisateur
- **THEN** la version HTML est consultable dans un navigateur sans aucun outil technique, et la version Markdown est versionnée dans le dépôt

#### Scenario: Couverture des usages quotidiens
- **WHEN** le manuel est comparé aux écrans réels du cœur métier (clients, demandes, factures, compta, KPI, œuvres, tableau de bord, planning)
- **THEN** chaque écran et chaque parcours quotidien y est décrit, à jour avec la version livrée

### Requirement: Documentation technique
Le système de documentation SHALL fournir une documentation technique en Markdown et en HTML comprenant le schéma de la base de données, l'architecture du SI et les procédures de déploiement, de sauvegarde et de restauration.

#### Scenario: Schéma de la base documenté et conforme
- **WHEN** la documentation technique est comparée à la base réelle
- **THEN** le schéma documenté correspond exactement aux tables et colonnes en production (annexe A.1)

#### Scenario: Procédure de restauration exécutable par une personne tierce
- **WHEN** une personne tierce exécute la restauration complète en suivant uniquement la documentation technique
- **THEN** la base est restaurée fonctionnelle et l'application démarre dessus sans aide extérieure

#### Scenario: Procédures de déploiement et de sauvegarde documentées
- **WHEN** les procédures de déploiement et de sauvegarde sont exécutées depuis la documentation
- **THEN** chaque étape aboutit au résultat décrit (application déployée sur l'environnement cible, sauvegarde horodatée déposée sur le stockage externe)

### Requirement: Cahier de recette
Le système de documentation SHALL fournir un cahier de recette versionné consignant, pour chaque phase du projet, les cas de tests rejoués avec leur résultat attendu et leur résultat obtenu, et MUST porter la signature de Cécile attestant la validation finale.

#### Scenario: Rejeu complet consigné
- **WHEN** la recette globale est exécutée (rejeu des cas de tests F01–F16)
- **THEN** chaque cas de test apparaît dans le cahier de recette avec ses données, son résultat attendu et son résultat obtenu

#### Scenario: Test en échec pendant la recette
- **WHEN** un cas de test rejoué échoue ou produit un écart avec le résultat attendu
- **THEN** l'écart est consigné dans le cahier de recette avec le correctif appliqué, et le test est rejoué jusqu'à succès avant signature

#### Scenario: Signature de Cécile
- **WHEN** tous les cas de tests sont passés et la checklist de non-régression vérifiée
- **THEN** le cahier de recette archivé porte la signature de Cécile, validant la recette finale du projet

### Requirement: Documentation des prompts et outils de l'agent IA
Le système de documentation SHALL fournir, versionnées dans le dépôt, la documentation de tous les prompts de l'agent IA et de toutes les définitions d'outils, rédigées indépendamment de tout fournisseur de modèle.

#### Scenario: Inventaire complet des prompts
- **WHEN** la documentation des prompts est comparée aux prompts réellement utilisés par les flows
- **THEN** chaque prompt (annexe A.5 : réponse demande, récap KPI, planning, relance 1 an, brouillons de réponses) est répertorié avec son rôle, son flow d'origine et ses paramètres

#### Scenario: Indépendance fournisseur documentée
- **WHEN** le fournisseur du modèle IA est remplacé par un autre
- **THEN** la documentation permet d'effectuer le remplacement par simple changement de configuration, sans modification des prompts ni des définitions d'outils

#### Scenario: Outils MCP documentés
- **WHEN** un nouvel agent IA est branché sur le SI
- **THEN** chaque outil MCP exposé par le cœur métier est documenté (objet, entrées, sorties, erreurs possibles) de sorte que l'agent puisse l'utiliser sans accès au code
