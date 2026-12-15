# Spec Delta — `demandes`

## Purpose

Suivi des demandes entrantes (site, Instagram, WhatsApp, téléphone) rattachées à un client : enregistrement, progression dans le pipeline de statuts reçue → qualifiée → devis envoyé → acceptée/refusée, et pilotage visuel depuis l'écran `/demandes`.

## ADDED Requirements

### Requirement: Enregistrement d'une demande
Le système SHALL permettre d'enregistrer une demande rattachée à un client existant, avec son canal (`formulaire | instagram | whatsapp | telephone`), son type de séance, le contenu du message et sa date. Une demande sans client rattaché MUST être rejetée.

#### Scenario: Demande liée à un client existant
- **WHEN** une demande est créée avec un identifiant client existant et des données valides
- **THEN** le système confirme la création et la demande apparaît dans le pipeline avec le statut `recue`

#### Scenario: Demande sans client
- **WHEN** une demande est créée sans identifiant client ou avec un identifiant inexistant
- **THEN** le système la rejette avec une erreur `422` sans créer la demande

#### Scenario: Canal ou type non autorisé
- **WHEN** une demande est créée avec un canal ou un type de séance hors des valeurs autorisées
- **THEN** le système répond `422` sans créer la demande

### Requirement: Changement de statut
Le système SHALL permettre de faire progresser une demande dans le pipeline `recue → qualifiee → devis_envoye → acceptee | refusee`. Tout changement de statut MUST être persisté et reflété immédiatement dans le pipeline, et la date de réponse MUST être enregistrée lorsqu'une réponse est envoyée.

#### Scenario: Changement de statut persisté
- **WHEN** le statut d'une demande est changé (ex. `recue` → `qualifiee`)
- **THEN** la relecture de la demande retourne le nouveau statut

#### Scenario: Statut invalide
- **WHEN** un statut hors des valeurs autorisées est demandé
- **THEN** le système répond `422` sans modifier la demande

### Requirement: Pipeline visuel avec glisser-déposer
L'écran `/demandes` SHALL afficher les demandes réparties par statut dans un pipeline en colonnes, et permettre de changer le statut d'une demande par glisser-déposer d'une colonne à l'autre. Le déplacement MUST déclencher l'enregistrement du nouveau statut.

#### Scenario: Déplacement d'une carte
- **WHEN** une carte de demande est déposée sur la colonne d'un autre statut
- **THEN** le statut de la demande est mis à jour et la carte reste dans sa nouvelle colonne après rechargement

#### Scenario: Échec du changement
- **WHEN** le dépôt échoue côté serveur (erreur de validation)
- **THEN** la carte revient dans sa colonne d'origine et un message d'erreur est affiché

### Requirement: Filtre du pipeline par canal
L'écran `/demandes` SHALL permettre de filtrer les demandes par canal (`formulaire | instagram | whatsapp | telephone`) et par type de séance. Le filtre MUST restreindre toutes les colonnes du pipeline aux seules demandes correspondantes.

#### Scenario: Filtrage par canal
- **WHEN** le filtre est positionné sur un canal (ex. `instagram`)
- **THEN** toutes les colonnes du pipeline n'affichent que les demandes de ce canal

#### Scenario: Filtre combiné
- **WHEN** le filtre combine un canal et un type de séance
- **THEN** seules les demandes correspondant aux deux critères sont affichées
