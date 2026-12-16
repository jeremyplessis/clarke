# Spec Delta — `planning-hebdo`

## Purpose

Génération automatique du planning de travail hebdomadaire de Cécile Plessis à partir de ses RDV Fotostudio et de ses tâches récurrentes, avec notification dans l'application et par mail, et consultation/cochage des tâches sur l'écran `/planning` depuis Mac ou iPhone.

## ADDED Requirements

### Requirement: Génération automatique du planning hebdomadaire
Chaque dimanche à 20h, le système SHALL générer automatiquement le planning de la semaine suivante (lundi à dimanche), en y rassemblant les RDV Fotostudio prévus sur cette période et les tâches récurrentes. Un planning déjà généré pour une même semaine MUST être régénéré sans créer de doublon.

#### Scenario: Dimanche soir, semaine avec RDV
- **GIVEN** des RDV Fotostudio et des tâches récurrentes définies pour la semaine suivante
- **WHEN** le cron du dimanche 20h s'exécute
- **THEN** un planning unique pour la semaine suivante est généré, contenant les RDV et les tâches récurrentes

#### Scenario: Quatre dimanches consécutifs
- **WHEN** quatre dimanches consécutifs passent avec le cron actif
- **THEN** quatre plannings sont générés, un par semaine, sans doublon ni perte

#### Scenario: Semaine sans aucun RDV Fotostudio
- **WHEN** le cron s'exécute pour une semaine sans RDV Fotostudio
- **THEN** un planning est quand même généré avec les tâches récurrentes, sans erreur

### Requirement: Intégration des RDV Fotostudio
Le système SHALL importer dans le planning les RDV Fotostudio de la semaine suivante (date/heure, type, client, lieu) via le connecteur Fotostudio. Si Fotostudio est momentanément indisponible, la génération MUST échouer proprement et notifier l'incident sans écraser un planning existant.

#### Scenario: RDV importés
- **GIVEN** trois RDV Fotostudio planifiés dans la semaine suivante
- **WHEN** le planning de cette semaine est généré
- **THEN** les trois RDV apparaissent dans le planning avec leurs date/heure et informations client

#### Scenario: Fotostudio indisponible
- **WHEN** le cron s'exécute alors que Fotostudio ne répond pas
- **THEN** aucune donnée RDV n'est inventée, l'erreur est signalée à Cécile et un nouveau planning partiel (tâches récurrentes seules) n'est créé que s'il n'existe pas déjà pour la semaine

### Requirement: Tâches récurrentes et pré-cochage des actions automatiques
Le planning généré SHALL contenir les tâches récurrentes définies par Cécile. Les tâches correspondant à des actions déjà parties seules (ex. mail de confirmation automatique) MUST apparaître pré-cochées dans le planning.

#### Scenario: Tâches récurrentes présentes
- **GIVEN** des tâches récurrentes hebdomadaires définies (ex. communication, relances)
- **WHEN** le planning de la semaine est généré
- **THEN** chaque tâche récurrente apparaît dans le planning de la semaine concernée

#### Scenario: Pré-cochage des actions automatiques
- **GIVEN** un RDV Fotostudio dont le mail de confirmation a déjà été envoyé automatiquement
- **WHEN** le planning contenant ce RDV est généré
- **THEN** la tâche « mail de confirmation » associée à ce RDV apparaît déjà cochée

### Requirement: Notification de la génération
À chaque génération d'un planning, le système SHALL notifier Cécile par deux canaux : une notification dans l'application (visible au prochain affichage, notamment sur le tableau de bord) et un mail récapitulatif du planning de la semaine.

#### Scenario: Notification appli et mail
- **WHEN** le planning de la semaine suivante est généré le dimanche 20h
- **THEN** une notification est enregistrée dans l'application et un mail récapitulatif listant RDV et tâches est envoyé à Cécile

### Requirement: Écran de consultation du planning
Le système SHALL exposer un écran `/planning` présentant le planning de la semaine courante et les semaines à venir, utilisable sur Mac et iPhone, avec possibilité d'ajouter des tâches manuelles.

#### Scenario: Consultation du planning
- **GIVEN** un planning généré pour la semaine courante
- **WHEN** Cécile ouvre l'écran `/planning`
- **THEN** le planning de la semaine est affiché avec ses RDV et ses tâches

#### Scenario: Ajout d'une tâche manuelle
- **WHEN** Cécile ajoute une tâche manuelle depuis l'écran `/planning`
- **THEN** la tâche apparaît dans le planning de la semaine concernée, après rechargement de l'écran

### Requirement: Cochage persistant des tâches
Le système SHALL persister l'état (cochée / décochée) de chaque tâche du planning. Cocher ou décocher une tâche MUST rester effectif après rechargement de l'écran ou consultation depuis un autre appareil (Mac ou iPhone).

#### Scenario: Cocher une tâche
- **WHEN** Cécile coche une tâche du planning sur son iPhone
- **THEN** la tâche est enregistrée comme faite et apparaît cochée quand elle rouvre `/planning` depuis son Mac

#### Scenario: Décocher une tâche
- **WHEN** Cécile décoche une tâche précédemment cochée
- **THEN** la tâche revient à l'état « à faire » et cet état est persisté
