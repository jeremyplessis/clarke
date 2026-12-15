# Spec Delta — `relance-fidelisation`

## Purpose

Envoyer automatiquement, le jour du premier anniversaire d'un bébé photographié en séance nouveau-né, un mail de relance personnalisé qui félicite la famille et propose un tirage offert si elle réserve une séance dans les trois mois. Cela supprime la validation manuelle mail par mail et le risque d'oubli identifié dans la fiche I.

## ADDED Requirements

### Requirement: Détection quotidienne des premier·s anniversaires
Chaque jour à 9h, le système SHALL identifier les clients dont la date de naissance enregistrée vaut exactement la date du jour moins un an. Les clients sans date de naissance renseignée MUST être ignorés sans provoquer d'erreur.

#### Scenario: Famille dont le bébé fête son premier anniversaire
- **GIVEN** un client enregistré avec une date de naissance égale à la date du jour moins un an
- **WHEN** le cron quotidien de 9h s'exécute
- **THEN** ce client est retenu pour l'envoi d'une relance

#### Scenario: Famille sans date de naissance
- **GIVEN** un client sans date de naissance renseignée
- **WHEN** le cron quotidien de 9h s'exécute
- **THEN** ce client est ignoré, sans erreur et sans envoi

#### Scenario: Bébé né il y a 11 mois ou 13 mois
- **GIVEN** des clients dont la date de naissance ne vaut pas exactement la date du jour moins un an
- **WHEN** le cron quotidien de 9h s'exécute
- **THEN** aucun de ces clients n'est retenu pour une relance

#### Scenario: Aucune famille concernée
- **WHEN** le cron s'exécute un jour où aucun bébé ne fête son premier anniversaire
- **THEN** aucun mail n'est envoyé et l'exécution se termine sans erreur

### Requirement: Mail personnalisé généré par l'agent IA
Pour chaque client retenu, le système SHALL produire via l'agent IA (prompt versionné `relance-1an.md`) un mail personnalisé : prénom du parent, prénom du bébé, civilité adaptée (il/elle), rappel de la séance nouveau-né, ton chaleureux, familial et court. Le prompt et sa version MUST être traçables dans le dépôt, indépendamment du fournisseur d'IA.

#### Scenario: Mail personnalisé avec prénom et civilité
- **GIVEN** deux familles fictives retenues le même jour, avec des prénoms et des bébés de sexes différents
- **WHEN** les mails sont générés
- **THEN** chaque mail contient le prénom du parent et du bébé concernés et emploie la civilité adaptée (il/elle) — les deux mails sont distincts et cohérents chacun avec sa famille

#### Scenario: Changement de fournisseur d'agent IA
- **GIVEN** un fournisseur d'agent IA configuré (ex. Claude)
- **WHEN** la configuration est changée pour un autre fournisseur (ex. Mistral) sans autre modification
- **THEN** les mails produits respectent le même format de sortie (objet + corps) et les mêmes consignes de personnalisation

### Requirement: Offre de tirage sous 3 mois
Le mail généré SHALL comporter l'offre d'un tirage offert à condition que la famille réserve une séance dans les trois mois suivants.

#### Scenario: Offre présente dans le mail
- **WHEN** un mail de relance est généré pour une famille
- **THEN** le corps du mail mentionne explicitement l'offre d'un tirage réservable dans les 3 mois

### Requirement: Envoi automatique via Fotostudio/Gmail
Le système SHALL envoyer automatiquement chaque mail généré via Fotostudio ou Gmail, sans validation manuelle de Cécile, à l'adresse email enregistrée du client. Un même anniversaire MUST donner lieu à un seul envoi, même si le flow s'exécute à nouveau.

#### Scenario: Envoi automatique
- **WHEN** le mail personnalisé d'une famille est généré
- **THEN** il est envoyé automatiquement à l'adresse du client et Cécile n'a aucune action à réaliser

#### Scenario: Pas de double envoi
- **GIVEN** une famille dont le mail d'anniversaire a déjà été envoyé
- **WHEN** le flow s'exécute à nouveau le même jour
- **THEN** aucun nouveau mail n'est envoyé pour cette famille

#### Scenario: Échec d'envoi
- **WHEN** l'envoi du mail échoue (adresse invalide, service indisponible)
- **THEN** l'échec est journalisé et signalé à Cécile, sans interrompre l'envoi des autres mails du jour
