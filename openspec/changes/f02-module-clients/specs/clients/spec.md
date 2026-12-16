# Spec Delta — `clients`

## Purpose

Référentiel unique des clients du cœur métier : création, consultation détaillée avec historique, modification et effacement RGPD des fiches clients, avec recherche et filtres depuis l'écran `/clients`.

## ADDED Requirements

### Requirement: Création d'un client
Le système SHALL permettre de créer un client avec les champs nom, prénom, email, téléphone, type, source, date_naissance et notes (schéma A.1 du cahier des charges). Le client créé MUST être immédiatement consultable dans la liste et son détail.

#### Scenario: Création visible dans la liste
- **WHEN** un client est créé avec des données valides (ex. nom, prénom, email, type `particulier`, source `site`)
- **THEN** le système confirme la création et le client apparaît dans la liste des clients

### Requirement: Validation des données client
Le système SHALL rejeter avec une erreur `422` toute création ou modification de client portant un email au format invalide ou une valeur non autorisée pour `type` ou `source`.

#### Scenario: Email invalide
- **WHEN** un client est créé ou modifié avec un email au format invalide (ex. sans `@`)
- **THEN** le système répond `422` sans créer ni modifier la fiche, en indiquant le champ en cause

#### Scenario: Valeur non autorisée
- **WHEN** un client est créé avec un `type` ou une `source` hors des valeurs autorisées (`particulier | galerie | collectivite` / `site | instagram | whatsapp | bouche-a-oreille`)
- **THEN** le système répond `422` sans créer la fiche

### Requirement: Consultation d'un client
Le système SHALL exposer le détail d'un client avec son historique (demandes, séances, factures rattachées). Un identifiant client inexistant MUST retourner une erreur `404`.

#### Scenario: Détail avec historique
- **WHEN** le détail d'un client existant est demandé
- **THEN** le système retourne la fiche complète et la liste de ses demandes, séances et factures rattachées

#### Scenario: Client inexistant
- **WHEN** le détail d'un identifiant client inexistant est demandé
- **THEN** le système répond `404` sans divulguer de donnée

### Requirement: Modification d'un client
Le système SHALL permettre de modifier tout champ d'une fiche client existante ; les nouvelles valeurs MUST remplacer les anciennes et être persistées.

#### Scenario: Mise à jour persistée
- **WHEN** un champ d'un client existant est modifié (ex. numéro de téléphone)
- **THEN** le système confirme la modification et le détail du client retourne la nouvelle valeur

### Requirement: Effacement d'un client (RGPD)
Le système SHALL permettre d'effacer une fiche client sur demande (droit à l'effacement) : la fiche MUST disparaître du référentiel et de la liste. Les données purement personnelles rattachées MUST être effacées ou anonymisées, tandis que les écritures comptables liées MUST être conservées (obligation légale de conservation).

#### Scenario: Disparition après suppression
- **WHEN** un client sans données rattachées est supprimé
- **THEN** il n'apparaît plus dans la liste et son identifiant retourne `404`

#### Scenario: Client avec données rattachées
- **WHEN** un client ayant des demandes ou factures est supprimé
- **THEN** ses données personnelles disparaissent et ses écritures comptables restent exploitables pour la comptabilité

### Requirement: Recherche et filtres sur la liste des clients
Le système SHALL fournir une liste des clients filtrable par nom, type et source, avec recherche par nom, et pagination. Les filtres combinés MUST restreindre la liste aux seuls clients correspondant à tous les critères.

#### Scenario: Recherche par nom
- **WHEN** une recherche est lancée sur un fragment de nom
- **THEN** la liste n'affiche que les clients dont le nom contient ce fragment

#### Scenario: Filtre par type et source
- **WHEN** la liste est filtrée par type et/ou source
- **THEN** seuls les clients correspondant aux critères choisis sont affichés
