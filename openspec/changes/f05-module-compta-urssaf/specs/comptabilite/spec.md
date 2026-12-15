# Spec Delta — `comptabilite`

## Purpose

Pilotage comptable du cœur métier : calcul automatique du montant URSSAF trimestriel et des charges à mettre de côté depuis les écritures, consultation des écritures filtrables par période et catégorie avec solde de banque, et export CSV depuis l'écran `/compta`.

## ADDED Requirements

### Requirement: Calcul du montant URSSAF trimestriel
Le système SHALL calculer, pour un trimestre donné (`AAAA-Tn`), le montant à déclarer à l'URSSAF à partir des encaissements enregistrés dans les écritures du trimestre, en appliquant le taux de cotisations paramétré (régime micro-entreprise, prestations artisanales). Un trimestre sans encaissement MUST retourner un montant de `0`.

#### Scenario: Trimestre avec encaissements
- **WHEN** le calcul URSSAF est demandé pour un trimestre contenant des écritures d'encaissement
- **THEN** le système retourne le montant à déclarer, égal au taux paramétré appliqué au chiffre d'affaires encaissé du trimestre

#### Scenario: Trimestre sans données
- **WHEN** le calcul URSSAF est demandé pour un trimestre sans écriture d'encaissement
- **THEN** le système retourne un montant à déclarer de `0` sans erreur

#### Scenario: Trimestre invalide
- **WHEN** le calcul URSSAF est demandé avec un format de trimestre invalide
- **THEN** le système répond `422` sans retourner de montant

### Requirement: Détail du calcul par catégorie
Le système SHALL retourner, avec le montant à déclarer, un détail par catégorie du chiffre d'affaires (ex. séances, produits, cartes cadeaux, œuvres) permettant de vérifier le calcul manuellement.

#### Scenario: Vérification manuelle
- **WHEN** le calcul URSSAF est demandé pour un trimestre passé
- **THEN** la somme des montants du détail par catégorie est égale au chiffre d'affaires encaissé, et au montant à déclarer une fois le taux appliqué

### Requirement: Charges à mettre de côté
Le système SHALL calculer, pour une période donnée, le montant de charges à mettre de côté à partir des encaissements de la période, selon un pourcentage paramétrable. Ce montant MUST être visible sur l'écran `/compta`.

#### Scenario: Provision sur le mois
- **WHEN** l'écran `/compta` est consulté pour un mois contenant des encaissements
- **THEN** le montant de charges à mettre de côté est affiché, cohérent avec les encaissements du mois et le pourcentage configuré

### Requirement: Écritures filtrables
Le système SHALL exposer les écritures filtrables par période (mois ou trimestre) et par catégorie (`vente | achat | charge | banque`). Les filtres combinés MUST restreindre le résultat aux seules écritures correspondant à tous les critères.

#### Scenario: Filtre par catégorie
- **WHEN** les écritures sont filtrées sur une catégorie (ex. `vente`)
- **THEN** seules les écritures de cette catégorie sont retournées, pour la période demandée

#### Scenario: Solde de banque
- **WHEN** l'écran `/compta` est consulté
- **THEN** le solde du compte `512` banque est affiché, égal à la somme des écritures du compte

### Requirement: Export CSV des écritures
Le système SHALL permettre d'exporter en CSV l'ensemble des écritures correspondant aux filtres actifs (période, catégorie). Le fichier exporté MUST être exploitable dans un tableur, avec une ligne d'en-tête et un montant par ligne.

#### Scenario: Export d'une période filtrée
- **WHEN** un export CSV est demandé avec un filtre de période et de catégorie actifs
- **THEN** le fichier retourné contient exactement les écritures filtrées, ouvrable dans un tableur avec colonnes dates, libellés, comptes, débits et crédits
