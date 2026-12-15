# Spec Delta — `recap-kpi-hebdo`

## Purpose

Envoyer chaque lundi matin à Cécile Plessis un récapitulatif hebdomadaire de ses indicateurs de pilotage, rédigé par l'agent IA, qui met en avant ce qui ne va pas et suggère une action concrète. Cela répond au besoin de la fiche K : savoir quoi regarder chaque semaine sans ouvrir le tableau de bord.

## ADDED Requirements

### Requirement: Récapitulatif hebdomadaire des KPI
Chaque lundi à 8h, le système SHALL envoyer à Cécile par mail un récapitulatif des indicateurs du mois en cours (chiffre d'affaires, nombre de demandes, taux de conversion, comparaison avec le mois précédent), généré par l'agent IA à partir du tableau de bord KPI. Le prompt utilisé (version `recap-kpi.md`) MUST être versionné dans le dépôt, indépendamment du fournisseur d'IA, et le mail MUST rester structuré et court (3 sections maximum).

#### Scenario: Récap du lundi reçu avec les chiffres du mois
- **WHEN** le cron du lundi 8h s'exécute
- **THEN** Cécile reçoit un mail contenant les indicateurs du mois en cours (CA, demandes, taux de conversion) comparés au mois précédent

#### Scenario: Période sans données
- **GIVEN** un mois en cours sans aucune donnée (aucune facture, aucune demande)
- **WHEN** le récap hebdo est généré
- **THEN** le mail est envoyé avec des indicateurs à zéro et une mention claire de l'absence de données, sans erreur

### Requirement: Alerte prioritaire sur baisse de chiffre d'affaires
Le récap généré SHALL comporter une alerte prioritaire, mise en tête du mail, lorsque le chiffre d'affaires du mois en cours est en baisse de plus de 20 % par rapport à la même étape du mois précédent. Cette alerte MUST être absente quand la baisse est inférieure ou égale à 20 % ou en cas de hausse.

#### Scenario: Baisse de CA supérieure à 20 %
- **GIVEN** un chiffre d'affaires du mois en cours en baisse de plus de 20 % par rapport au mois précédent
- **WHEN** le récap hebdo est généré
- **THEN** le mail comporte une alerte prioritaire signalant explicitement cette baisse

#### Scenario: Baisse modérée ou hausse
- **GIVEN** un chiffre d'affaires en baisse de moins de 20 %, stable ou en hausse
- **WHEN** le récap hebdo est généré
- **THEN** aucune alerte prioritaire de baisse n'apparaît dans le mail

### Requirement: Action concrète suggérée
Chaque récap SHALL suggérer une action concrète réalisable dans la semaine, adaptée aux indicateurs de la période. Le mail MUST rester factuel : les chiffres cités MUST correspondre aux données du tableau de bord KPI.

#### Scenario: Action suggérée présente
- **WHEN** Cécile reçoit le récap hebdo
- **THEN** le mail contient au moins une suggestion d'action concrète pour la semaine à venir

#### Scenario: Chiffres fidèles aux données
- **GIVEN** un tableau de bord KPI affichant des valeurs connues
- **WHEN** le récap est généré par l'agent IA
- **THEN** les chiffres repris dans le mail correspondent exactement aux valeurs du tableau de bord

### Requirement: Fiabilité de l'envoi
En cas d'indisponibilité de l'agent IA ou d'échec d'envoi du mail, le système SHALL retenter l'envoi et, à défaut, signaler l'incident à Cécile par la notification de l'application. Le récap MUST partir une fois et une seule chaque lundi.

#### Scenario: Agent IA indisponible le lundi 8h
- **WHEN** le cron s'exécute et l'agent IA ne répond pas
- **THEN** l'échec est journalisé, une nouvelle tentative a lieu dans la matinée, et Cécile est informée via l'application si aucune tentative n'aboutit
