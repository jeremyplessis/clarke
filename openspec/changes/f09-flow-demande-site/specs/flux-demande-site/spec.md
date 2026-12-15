# Spec Delta — `flux-demande-site`

## Purpose
Ce flow automatise le parcours d'une demande de séance arrivant par le formulaire du site WordPress : jusqu'ici, Cécile relançait la double saisie Fotostudio → suivi et rédigeait la réponse à la main. Le flow F1 crée le client, enregistre la demande et dépose un brouillon de réponse dans Fotostudio, sans intervention.

## ADDED Requirements

### Requirement: Déclenchement automatique sur nouvelle demande du site
Le système SHALL déclencher le traitement automatique à réception du webhook du site WordPress annonçant une nouvelle demande envoyée via le formulaire de contact. Chaque demande MUST déclencher un traitement.

#### Scenario: Nouvelle demande via le formulaire
- **WHEN** une demande est soumise via le formulaire de contact du site
- **THEN** le traitement automatique démarre sans aucune action de Cécile

#### Scenario: Traitement en série
- **WHEN** plusieurs demandes arrivent à quelques minutes d'intervalle
- **THEN** chacune est traitée intégralement, sans qu'aucune ne bloque les autres

### Requirement: Création ou mise à jour du client
Le système SHALL rattacher la demande à un client du cœur métier : créer le client s'il n'existe pas, ou mettre à jour ses coordonnées s'il est déjà connu (rattachement par email).

#### Scenario: Client inconnu
- **WHEN** une demande provient d'un email absent du cœur métier
- **THEN** un client est créé avec les coordonnées transmises (nom, prénom, email, téléphone si fourni, source « site »)

#### Scenario: Client déjà connu
- **WHEN** une demande provient d'un email déjà enregistré dans le cœur métier
- **THEN** aucune fiche client en double n'est créée et la demande est rattachée au client existant

### Requirement: Enregistrement de la demande au statut « recue »
Le système SHALL créer dans le cœur métier une demande liée au client, avec le canal « formulaire », le type de séance transmis et le contenu du message, au statut « recue ».

#### Scenario: Demande créée
- **GIVEN** un client créé ou mis à jour à l'étape précédente
- **WHEN** l'enregistrement de la demande aboutit
- **THEN** la demande existe dans le suivi avec le statut « recue », le canal « formulaire », le type de séance et le contenu du message transmis

#### Scenario: Demande visible dans le pipeline
- **WHEN** Cécile ouvre l'écran `/demandes` du cœur métier après l'arrivée d'une demande du site
- **THEN** la nouvelle demande apparaît dans la colonne « reçue » du pipeline

### Requirement: Brouillon de réponse généré par l'agent IA
Le système SHALL produire un brouillon de réponse personnalisé via l'agent IA (prompt versionné `demande-reponse.md`), en intégrant les données du client et de la demande, puis le déposer comme brouillon dans Fotostudio via son connecteur MCP, prêt à être relu et envoyé.

#### Scenario: Brouillon déposé dans Fotostudio
- **WHEN** la demande est enregistrée et l'agent IA a répondu
- **THEN** un brouillon de réponse est déposé dans Fotostudio, rattaché à la demande, sans être envoyé automatiquement au prospect

#### Scenario: Brouillon conforme au prompt
- **WHEN** le brouillon est relu par Cécile
- **THEN** il respecte les consignes du prompt versionné (ton chaleureux et concis, lien vers la page de la séance concernée, proposition d'un appel de 15 minutes, aucun prix par écrit)

### Requirement: Passage au statut « qualifiee » après dépôt du brouillon
Le système SHALL faire passer la demande du statut « recue » au statut « qualifiee » une fois le brouillon déposé dans Fotostudio.

#### Scenario: Statut mis à jour
- **GIVEN** une demande au statut « recue » dont le brouillon vient d'être déposé dans Fotostudio
- **WHEN** la mise à jour du statut est traitée
- **THEN** la demande affiche le statut « qualifiee » dans le suivi du cœur métier

### Requirement: Demandes incomplètes gérées gracieusement
Une demande sans email (ou avec des données insuffisantes) MUST être gérée sans interrompre le flow ni créer de données incohérentes : l'incident est tracé et signalé, et les demandes suivantes continuent d'être traitées.

#### Scenario: Demande sans email
- **WHEN** une demande arrive du site sans adresse email exploitable
- **THEN** aucune demande orpheline ni client incomplet n'est créé, l'incident est tracé et Cécile est informée

#### Scenario: Échec d'une étape intermédiaire
- **WHEN** une étape du traitement échoue (par exemple dépôt du brouillon Fotostudio impossible)
- **THEN** l'erreur est tracée avec l'étape en cause, sans bloquer le traitement des demandes suivantes
