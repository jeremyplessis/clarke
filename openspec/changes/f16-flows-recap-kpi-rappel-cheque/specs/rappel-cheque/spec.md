# Spec Delta — `rappel-cheque`

## Purpose

Rappeler automatiquement à Cécile Plessis les paiements reçus par chèque qu'elle n'a pas encore déposés à la banque, afin d'éliminer le risque d'oubli identifié dans la fiche D (« paiement par chèque sans rappel de dépôt ») qui peut entraîner perte ou péremption du chèque. Les rappels cessent dès que le chèque est marqué déposé.

## ADDED Requirements

### Requirement: Détection quotidienne des chèques non déposés
Chaque jour à 10h, le système SHALL identifier les factures payées par chèque (moyen de paiement `cheque`) dont le paiement a été enregistré depuis plus de 7 jours et qui ne sont pas marquées comme déposées en banque. Les chèques déposés depuis 7 jours ou moins MUST être exclus.

#### Scenario: Chèque reçu il y a 8 jours non déposé
- **GIVEN** une facture payée par chèque dont le paiement a été enregistré il y a 8 jours et jamais marquée déposée
- **WHEN** le cron quotidien de 10h s'exécute
- **THEN** cette facture est identifiée et une alerte est envoyée à Cécile

#### Scenario: Chèque reçu il y a 2 jours
- **GIVEN** une facture payée par chèque dont le paiement a été enregistré il y a 2 jours
- **WHEN** le cron quotidien de 10h s'exécute
- **THEN** aucune alerte n'est envoyée pour ce chèque

#### Scenario: Aucun chèque en retard de dépôt
- **WHEN** le cron s'exécute alors qu'aucun chèque n'est en attente de dépôt depuis plus de 7 jours
- **THEN** aucune alerte n'est envoyée et l'exécution se termine sans erreur

### Requirement: Alerte à Cécile
Pour chaque chèque non déposé identifié, le système SHALL alerter Cécile par deux canaux : une notification dans l'application (visible dans les alertes du tableau de bord) et un mail indiquant le numéro et le montant de la facture concernée, la date d'encaissement et l'ancienneté du chèque.

#### Scenario: Alerte appli et mail reçues
- **GIVEN** un chèque identifié comme non déposé depuis plus de 7 jours
- **WHEN** l'alerte est déclenchée
- **THEN** une notification apparaît dans l'application et un mail détaillé (facture, montant, date d'encaissement, ancienneté) est envoyé à Cécile

#### Scenario: Plusieurs chèques en retard
- **GIVEN** plusieurs chèques non déposés depuis plus de 7 jours
- **WHEN** le cron s'exécute
- **THEN** chaque chèque est listé dans l'alerte du jour, sans qu'aucun ne soit omis

### Requirement: Cessation des rappels après dépôt
Le système SHALL permettre de marquer un chèque comme déposé en banque. Dès qu'un chèque est marqué déposé, les rappels pour ce chèque MUST cesser immédiatement ; tant qu'il ne l'est pas, le rappel quotidien persiste.

#### Scenario: Marquer le chèque déposé
- **GIVEN** un chèque sous alerte de rappel
- **WHEN** Cécile le marque déposé depuis l'application
- **THEN** aucune nouvelle alerte n'est émise pour ce chèque lors des exécutions suivantes

#### Scenario: Rappel persistant tant que non déposé
- **GIVEN** un chèque alerté hier et toujours non déposé
- **WHEN** le cron du jour s'exécute
- **THEN** l'alerte est renvoyée pour ce chèque

### Requirement: Périmètre limité aux paiements par chèque
La détection SHALL concerner exclusivement les factures dont le moyen de paiement enregistré est `cheque`. Les paiements par virement, espèces ou carte MUST être exclus du contrôle de dépôt.

#### Scenario: Facture payée par virement ancienne
- **GIVEN** une facture payée par virement il y a 15 jours
- **WHEN** le cron quotidien de 10h s'exécute
- **THEN** aucune alerte de dépôt n'est émise pour cette facture
