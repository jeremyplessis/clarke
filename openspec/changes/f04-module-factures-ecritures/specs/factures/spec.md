# Spec Delta — `factures`

## Purpose

Facturation du cœur métier : enregistrement des factures Fotostudio avec numérotation séquentielle sans trou, marquage des paiements générant automatiquement les écritures comptables (débit banque / crédit produit), et suivi depuis l'écran `/factures`.

## ADDED Requirements

### Requirement: Création d'une facture
Le système SHALL permettre d'enregistrer une facture rattachée à un client existant, avec son type (`acompte | solde | produit | carte_cadeau | oeuvre`), ses montants HT/TVA/TTC et l'identifiant Fotostudio correspondant. La facture créée MUST avoir le statut `emise` tant qu'aucun paiement n'est signalé.

#### Scenario: Facture acompte enregistrée
- **WHEN** une facture de type `acompte` est créée avec un client existant et des montants valides
- **THEN** le système confirme la création et la facture apparaît au statut `emise`

#### Scenario: Client inexistant ou type non autorisé
- **WHEN** une facture est créée sans client existant ou avec un type hors des valeurs autorisées
- **THEN** le système répond `422` sans créer la facture

### Requirement: Numérotation séquentielle sans trou
Le système SHALL attribuer à chaque facture un numéro unique au format `FAAAA-NNN` (année + séquence annuelle, ex. `F2027-001`), généré automatiquement et sans trou dans la séquence de chaque année.

#### Scenario: Numéros consécutifs
- **WHEN** plusieurs factures sont créées la même année
- **THEN** leurs numéros se suivent sans trou (ex. `F2027-001`, `F2027-002`, `F2027-003`)

#### Scenario: Changement d'année
- **WHEN** la première facture d'une nouvelle année est créée
- **THEN** la séquence repart à `001` pour cette année

### Requirement: Marquage d'une facture payée
Le système SHALL exposer une opération de paiement qui passe la facture au statut `payee` et enregistre la date de paiement et le moyen (`virement | cheque | especes | cb`). Ces informations MUST être persistées et visibles sur la facture.

#### Scenario: Facture marquée payée
- **WHEN** le paiement d'une facture au statut `emise` est signalé avec une date et un moyen de paiement
- **THEN** la facture passe au statut `payee` et sa relecture retourne la date et le moyen de paiement enregistrés

### Requirement: Génération automatique des écritures comptables
Lors du marquage payée, le système SHALL générer automatiquement les écritures comptables correspondantes dans la table `ecritures` : débit du compte banque `512` et crédit du compte produit `7xx`, pour le montant encaissé. Les écritures MUST être rattachées à la facture, et le solde du compte banque MUST refléter les paiements encaissés.

#### Scenario: Écritures générées au paiement
- **WHEN** une facture est marquée payée
- **THEN** les écritures débit `512` et crédit `7xx` sont créées, rattachées à la facture, pour le montant du paiement

#### Scenario: Solde banque à jour
- **WHEN** plusieurs factures payées ont généré leurs écritures
- **THEN** le solde du compte `512` banque reflète l'ensemble des montants encaissés

#### Scenario: Paiement annulé ou facture non concernée
- **WHEN** une facture est au statut `annulee` et un paiement est signalé
- **THEN** le système refuse l'opération sans générer d'écriture

### Requirement: Refus du double paiement
Le système SHALL refuser de marquer payée une facture déjà payée. Le second appel MUST retourner une erreur explicite et ne MUST générer aucune écriture supplémentaire.

#### Scenario: Second paiement refusé
- **WHEN** le paiement d'une facture déjà au statut `payee` est signalé une seconde fois
- **THEN** le système répond avec une erreur explicite (conflit) et les écritures de la facture restent inchangées

### Requirement: Écran de suivi des factures
L'écran `/factures` SHALL présenter la liste des factures avec leur statut (`emise`, `payee`, `en_retard`, `annulee`), un filtre par statut, le lien vers la facture dans Fotostudio, et une action « marquer payée ».

#### Scenario: Marquage payée depuis l'écran
- **WHEN** l'action « marquer payée » est utilisée sur une facture émise
- **THEN** la facture apparaît payée dans la liste après rafraîchissement

#### Scenario: Factures en retard visibles
- **WHEN** la liste est filtrée sur le statut `en_retard`
- **THEN** seules les factures en retard sont affichées
