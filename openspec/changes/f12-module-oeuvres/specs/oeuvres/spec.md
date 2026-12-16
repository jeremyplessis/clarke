# Spec Delta — `oeuvres`

## Purpose
Le module œuvres trace dans le cœur métier le catalogue artistique de Cécile et ses ventes, en remplaçant l'Excel de compta artiste devenu indigne de confiance (fiche J). Il relie chaque vente à une facture de type « oeuvre » et aux écritures comptables générées automatiquement, de bout en bout.

## ADDED Requirements

### Requirement: Gestion du catalogue d'œuvres
Le système SHALL permettre de créer, consulter, modifier et supprimer une œuvre avec ses attributs : titre, description, prix HT, technique, date de création, statut (`disponible` / `reservee` / `vendue`). La suppression d'une œuvre vendue MUST être refusée.

#### Scenario: Création d'une œuvre
- **WHEN** une œuvre est créée avec ses attributs complets (titre, prix HT, technique…)
- **THEN** elle est enregistrée au statut « disponible » et visible dans la liste des œuvres

#### Scenario: Modification d'une œuvre
- **GIVEN** une œuvre existante au statut « disponible »
- **WHEN** ses attributs sont modifiés (par exemple son prix ou sa description)
- **THEN** la modification est persistée et visible immédiatement dans la liste

#### Scenario: Suppression d'une œuvre vendue
- **GIVEN** une œuvre au statut « vendue »
- **WHEN** sa suppression est demandée
- **THEN** la suppression est refusée avec une erreur explicite, afin de préserver la traçabilité comptable de la vente

### Requirement: Écran des œuvres
Le système SHALL fournir un écran listant les œuvres avec leur statut, permettant la création, la modification, le changement de statut vers « reservee » et l'export de la liste.

#### Scenario: Liste et filtres
- **WHEN** Cécile ouvre l'écran des œuvres
- **THEN** toutes les œuvres s'affichent avec leur statut, filtrables par statut

#### Scenario: Export de la liste
- **WHEN** l'export de la liste des œuvres est demandé
- **THEN** un fichier exportable est produit contenant les œuvres avec leurs attributs et leur statut

### Requirement: Vente d'œuvre avec facture automatique
Le système SHALL permettre de marquer une œuvre vendue en renseignant l'acheteur (client existant) et le moyen de paiement, ce qui MUST générer automatiquement une facture de type « oeuvre » numérotée séquentiellement (`FAAAA-NNN`) rattachée à l'acheteur.

#### Scenario: Vente avec facture générée
- **GIVEN** une œuvre au statut « disponible » ou « reservee » et un client acheteur
- **WHEN** la vente est enregistrée
- **THEN** l'œuvre passe au statut « vendue », une facture de type « oeuvre » au prix HT de l'œuvre est créée et rattachée à l'acheteur

#### Scenario: Vente sans acheteur
- **WHEN** une vente est enregistrée sans client acheteur existant
- **THEN** l'opération est refusée avec une erreur explicite, aucune œuvre ni facture n'étant modifiée

#### Scenario: Œuvre déjà vendue
- **GIVEN** une œuvre au statut « vendue »
- **WHEN** une nouvelle vente de cette œuvre est tentée
- **THEN** l'opération est refusée avec une erreur explicite, sans facture en double

### Requirement: Écritures compta artiste générées
Le passage au paiement de la facture d'œuvre MUST générer automatiquement les écritures comptables selon les règles du module factures (débit banque / crédit produit), rendant la vente exploitable par la compta artiste, le calcul URSSAF et les KPI.

#### Scenario: Écritures après paiement
- **GIVEN** une facture de type « oeuvre » créée par une vente d'œuvre
- **WHEN** la facture est marquée payée
- **THEN** les écritures correspondantes sont générées et la vente d'œuvre est prise en compte dans la compta (URSSAF, KPI) au titre de cette facture
