# Spec Delta — `kpi`

## Purpose

Consolidation mensuelle des indicateurs de pilotage (CA, demandes, taux de conversion, nouveaux clients) alimentée automatiquement depuis les factures payées et les demandes, restituée avec comparaison à l'année précédente via l'endpoint `/kpi/dashboard` et l'écran `/kpi`.

## ADDED Requirements

### Requirement: Alimentation automatique des indicateurs
Le système SHALL maintenir les indicateurs mensuels à jour automatiquement : à chaque facture payée, le CA du mois correspondant MUST être mis à jour ; à chaque demande enregistrée, le nombre de demandes du mois MUST être mis à jour ; le nombre de nouveaux clients du mois MUST suivre les créations de clients.

#### Scenario: Facture payée
- **WHEN** une facture est marquée payée
- **THEN** le CA du mois de son paiement est mis à jour dans les indicateurs

#### Scenario: Demande enregistrée
- **WHEN** une demande est créée
- **THEN** le nombre de demandes du mois est mis à jour dans les indicateurs

### Requirement: Consultation des indicateurs d'une période
Le système SHALL exposer, pour une période `AAAA-MM`, tous les indicateurs du mois : CA, nombre de demandes, nombre de séances, nouveaux clients et taux de conversion. Une période sans données MUST retourner des indicateurs à zéro, sans erreur.

#### Scenario: Indicateurs d'un mois
- **WHEN** les indicateurs sont demandés pour un mois contenant des factures payées et des demandes
- **THEN** le système retourne le CA calculé depuis les factures payées du mois et le nombre de demandes du mois

#### Scenario: Période sans données
- **WHEN** les indicateurs sont demandés pour un mois sans aucune donnée
- **THEN** le système retourne des indicateurs à zéro sans erreur

#### Scenario: Période invalide
- **WHEN** les indicateurs sont demandés avec un format de période invalide
- **THEN** le système répond `422`

### Requirement: Taux de conversion
Le système SHALL calculer le taux de conversion d'un mois comme le rapport demandes `acceptee` / demandes reçues du mois. En l'absence de demande reçue, le taux MUST être `0`.

#### Scenario: Calcul du taux
- **WHEN** un mois compte des demandes reçues et des demandes acceptées
- **THEN** le taux de conversion retourné est égal au nombre de demandes acceptées divisé par le nombre de demandes reçues du mois

### Requirement: Comparaison avec l'année précédente
Le système SHALL retourner, avec les indicateurs du mois demandé, les mêmes indicateurs pour le mois correspondant de l'année précédente, pour permettre la comparaison N vs N-1.

#### Scenario: Comparaison N vs N-1
- **WHEN** les indicateurs sont demandés pour un mois d'une année disposant de données l'année précédente
- **THEN** la réponse contient les indicateurs du mois et ceux du même mois de l'année précédente

### Requirement: Écran de tableau de bord KPI
L'écran `/kpi` SHALL afficher les graphiques du CA mensuel, du nombre de demandes et du taux de conversion, avec la comparaison visuelle à l'année précédente, et permettre le changement de période. Une période sans données MUST afficher des graphiques vides et lisibles, sans message d'erreur.

#### Scenario: Affichage des graphiques
- **WHEN** l'écran `/kpi` est ouvert sur un mois avec des données
- **THEN** les graphiques CA, demandes et conversion s'affichent avec la comparaison N-1

#### Scenario: Mois sans données
- **WHEN** l'écran `/kpi` est ouvert sur un mois sans données
- **THEN** les graphiques s'affichent vides et propres, avec les indicateurs à zéro

#### Scenario: Changement de période
- **WHEN** la période est changée sur l'écran
- **THEN** tous les graphiques et indicateurs se recalculent pour la période choisie
