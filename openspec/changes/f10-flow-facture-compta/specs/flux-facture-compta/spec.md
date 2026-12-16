# Spec Delta — `flux-facture-compta`

## Purpose
Ce flow automatise la chaîne facture → compta qui coûte aujourd'hui une saisie manuelle complète à chaque paiement Fotostudio. À réception du webhook « paiement reçu », la facture est créée et marquée payée dans le cœur métier, les écritures comptables et les KPI se mettent à jour seuls, sans ressaisie ni intervention.

## ADDED Requirements

### Requirement: Déclenchement automatique sur paiement Fotostudio
Le système SHALL déclencher le traitement automatique à réception du webhook Fotostudio annonçant un paiement reçu. Chaque paiement MUST déclencher un traitement.

#### Scenario: Paiement reçu
- **WHEN** un paiement est enregistré dans Fotostudio (acompte, solde, produit ou carte cadeau)
- **THEN** le traitement automatique démarre sans aucune action de Cécile

### Requirement: Création de la facture dans le cœur métier
Le système SHALL créer la facture dans le cœur métier à partir des données du webhook (client, séance éventuelle, numéro, type, montants HT/TVA/TTC, moyen de paiement, identifiant Fotostudio).

#### Scenario: Facture créée au statut émis
- **WHEN** le traitement d'un paiement Fotostudio crée la facture
- **THEN** la facture existe dans le cœur métier avec son identifiant Fotostudio, son type, ses montants et son statut initial

### Requirement: Marquage payée et génération automatique des écritures
Le système SHALL marquer la facture payée avec la date et le moyen de paiement transmis, ce qui MUST générer automatiquement les écritures comptables (débit du compte banque 512, crédit du compte produit 7xx) et mettre à jour les KPI de la période, selon les règles du module factures.

#### Scenario: Écritures générées
- **GIVEN** une facture du cœur créée par le flow avec un paiement reçu
- **WHEN** la facture est marquée payée
- **THEN** les écritures correspondantes existent (débit banque, crédit produit), la facture affiche le statut « payee » avec sa date de paiement, et le KPI de la période reflète le nouveau chiffre d'affaires

#### Scenario: Solde banque cohérent
- **WHEN** plusieurs paiements ont été traités par le flow
- **THEN** le solde du compte banque calculé depuis les écritures correspond à la somme des paiements traités

### Requirement: Paiement en double ignoré
Le système SHALL détecter les paiements déjà traités (webhook rejoué ou doublon Fotostudio) grâce à l'identifiant Fotostudio et les ignorer : aucune facture en double, aucune écriture en double, aucune erreur. L'incident MUST être tracé.

#### Scenario: Webhook rejoué
- **GIVEN** un paiement Fotostudio déjà traité intégralement par le flow
- **WHEN** le même webhook est reçu une seconde fois
- **THEN** aucun doublon de facture ni d'écriture n'est créé, le traitement se termine silencieusement et l'incident est tracé

#### Scenario: Facture déjà existante mais non payée
- **GIVEN** une facture du cœur portant déjà l'identifiant Fotostudio reçu, non encore payée
- **WHEN** le webhook de paiement arrive pour cet identifiant
- **THEN** aucune facture en double n'est créée ; la facture existante est marquée payée et les écritures sont générées une seule fois

### Requirement: Erreurs traitées proprement
Une donnée de paiement incomplète ou invalide (payload insuffisant, client introuvable) MUST être gérée sans interrompre le flow ni créer d'écriture incohérente : l'incident est tracé et signalé, et les paiements suivants continuent d'être traités.

#### Scenario: Payload incomplet
- **WHEN** un webhook de paiement arrive sans les données minimales pour créer la facture
- **THEN** aucune écriture incohérente n'est créée, l'incident est tracé et Cécile est informée

#### Scenario: Échec d'une étape
- **WHEN** une étape du traitement échoue (par exemple appel API du cœur momentanément indisponible)
- **THEN** l'erreur est tracée avec l'étape en cause, sans blocage des paiements suivants, et le paiement peut être rejoué
