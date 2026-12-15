# Spec Delta — `performance`

## Purpose
Garanties mesurables de performance et de non-régression du SI de Cécile Plessis Photographe en conditions de recette : le cœur métier doit rester rapide (API, tableau de bord) et ne doit dégrader aucun des outils existants (Fotostudio, site WordPress) pendant les 4 semaines de rodage.

## ADDED Requirements

### Requirement: Temps de réponse de l'API
Le système SHALL répondre à toute requête API usuelle du cœur métier (consultation et écriture sur clients, demandes, séances, factures, écritures, KPI, œuvres) en moins de 500 ms, mesuré sur l'environnement de recette avec une volumétrie de données représentative de l'activité réelle.

#### Scenario: Requêtes de consultation usuelles
- **GIVEN** l'environnement de recette chargé avec une volumétrie de données représentative
- **WHEN** des requêtes de consultation usuelles sont envoyées à l'API (liste de clients, détail d'une demande, factures, indicateurs KPI)
- **THEN** chaque réponse est servie en moins de 500 ms

#### Scenario: Requêtes d'écriture usuelles
- **WHEN** une écriture usuelle est envoyée à l'API (création d'une demande, enregistrement d'un paiement, génération d'une écriture comptable)
- **THEN** la réponse, y compris la persistance en base, est servie en moins de 500 ms

#### Scenario: Période sans données
- **WHEN** une requête d'indicateurs porte sur une période ne contenant aucune donnée
- **THEN** la réponse est servie en moins de 500 ms avec des valeurs à zéro, sans erreur ni dégradation de performance

### Requirement: Chargement du tableau de bord
Le système SHALL charger le tableau de bord complet (l'ensemble des indicateurs, widgets et alertes visibles sans action supplémentaire) en moins de 2 secondes, sur Mac comme sur iPhone.

#### Scenario: Chargement sur Mac
- **GIVEN** l'environnement de recette avec une volumétrie représentative
- **WHEN** Cécile ouvre le tableau de bord depuis son Mac
- **THEN** tous les indicateurs et alertes sont affichés en moins de 2 secondes après la demande de la page

#### Scenario: Chargement sur iPhone
- **WHEN** Cécile ouvre le tableau de bord depuis son iPhone
- **THEN** la version responsive s'affiche complète en moins de 2 secondes, sans perte d'information par rapport à la version Mac

### Requirement: Absence d'impact sur les outils existants
Pendant toute la durée de la recette, le système MUST laisser Fotostudio et le site WordPress fonctionner strictement comme avant le projet : aucune erreur, aucune dégradation, aucune modification non prévue de leur comportement ou de leurs données.

#### Scenario: Fotostudio non impacté
- **WHEN** Cécile utilise Fotostudio pendant la période de rodage (consultation de dossiers, facturation, envois)
- **THEN** Fotostudio fonctionne comme avant le déploiement du SI : aucune erreur ni lenteur nouvelle, et aucune écriture n'y apparaît hors des flux explicitement prévus (rattachement de demandes, marquage de factures réglées)

#### Scenario: Site WordPress non impacté
- **WHEN** le site WordPress est consulté et son formulaire de contact est utilisé pendant la période de rodage
- **THEN** le site s'affiche et fonctionne comme avant le projet, et chaque demande du formulaire arrive à la fois dans Fotostudio et dans le suivi, sans duplication ni perte
