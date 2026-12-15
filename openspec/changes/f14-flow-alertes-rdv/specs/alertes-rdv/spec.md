# Spec Delta — `alertes-rdv`

## Purpose

Prévenir Cécile Plessis sur son iPhone moins d'une heure avant chaque rendez-vous Fotostudio, afin d'éliminer le risque d'oubli de RDV identifié comme le principal point de douleur de son quotidien. Chaque RDV déclenche exactement une notification push, quel que soit le nombre d'exécutions de la détection.

## ADDED Requirements

### Requirement: Détection périodique des RDV imminents
Le système SHALL rechercher automatiquement, toutes les 15 minutes, les RDV Fotostudio commençant dans moins d'une heure. Les RDV commençant dans une heure ou plus MUST être ignorés par cette détection.

#### Scenario: RDV dans 30 minutes
- **GIVEN** un RDV Fotostudio commençant dans 30 minutes
- **WHEN** la détection périodique s'exécute
- **THEN** ce RDV est identifié comme imminent et entre dans le processus de notification

#### Scenario: RDV dans 2 heures
- **GIVEN** un RDV Fotostudio commençant dans 2 heures
- **WHEN** la détection périodique s'exécute
- **THEN** aucune notification n'est envoyée pour ce RDV

#### Scenario: Aucun RDV imminent
- **WHEN** la détection périodique s'exécute alors qu'aucun RDV ne commence dans moins d'une heure
- **THEN** aucune notification n'est envoyée et l'exécution se termine sans erreur

### Requirement: Notification push iPhone
Pour chaque RDV imminent détecté, le système SHALL envoyer une notification push sur l'iPhone de Cécile contenant les informations essentielles du RDV : type de séance, heure de début, lieu et client concerné.

#### Scenario: Notification reçue avec les détails du RDV
- **GIVEN** un RDV imminent (séance famille, 14h00, lieu et client renseignés)
- **WHEN** la notification est envoyée
- **THEN** Cécile reçoit sur son iPhone un push affichant le type de séance, l'heure, le lieu et le nom du client

#### Scenario: Échec d'envoi du push
- **WHEN** le service de notification push ne répond pas
- **THEN** l'échec est journalisé et signalé sans interrompre le reste du traitement, et le RDV reste éligible à une nouvelle tentative tant qu'il est imminent et jamais notifié

### Requirement: Unicité de la notification par RDV
Le système SHALL envoyer au plus une notification par RDV. Plusieurs exécutions de la détection détectant le même RDV imminent MUST provoquer une seule notification, et l'état « déjà notifié » MUST persister.

#### Scenario: Détection répétée du même RDV
- **GIVEN** un RDV imminent déjà notifié lors d'une exécution précédente
- **WHEN** les exécutions suivantes de la détection (15 min plus tard, etc.) trouvent à nouveau ce RDV
- **THEN** aucune nouvelle notification n'est envoyée pour ce RDV

#### Scenario: RDV renotifié après échec initial
- **GIVEN** un RDV imminent dont l'envoi de notification a échoué et n'a jamais abouti
- **WHEN** l'exécution suivante le détecte à nouveau
- **THEN** une nouvelle tentative d'envoi est effectuée, jusqu'à obtenir une notification effectivement délivrée

### Requirement: Notification ciblée sur les RDV maintenus
La détection SHALL porter sur les RDV Fotostudio à venir (statut planifié), à l'exclusion des RDV annulés ou déjà réalisés.

#### Scenario: RDV annulé
- **GIVEN** un RDV annulé dans Fotostudio alors qu'il était imminent
- **WHEN** la détection périodique s'exécute
- **THEN** aucune notification n'est envoyée pour ce RDV annulé
