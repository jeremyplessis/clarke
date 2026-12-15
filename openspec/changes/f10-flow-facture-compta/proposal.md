# Proposal — F10 : Flow F2 — facture Fotostudio → compta automatique

> Change OpenSpec `f10-flow-facture-compta` — Fonctionnalité **F10** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** ([fiche D](../../../documentation/fiches-cas-utilisation/fiche-d.md) : moment métier « Contrat et acompte »).

## Why

Aujourd'hui, chaque paiement reçu déclenche une chaîne entièrement manuelle : marquer la facture « réglée » dans Fotostudio, télécharger le PDF, ressaisir dans l'Excel de suivi annuel et les comptes (fiche D : « toute cette chaîne manuelle », au moins 1 fois/semaine). Le module factures/écritures (F04) et le hub (F07) sont prêts : ce change construit le flow F2 (annexe A.4, séquence A.8.2) pour que la compta se tienne toute seule, sans ressaisie. Dépendances : **F04** (factures + écritures auto), **F07** (hub).

## What Changes

- Construction du flow Activepieces **F2 `facture-to-compta`** déclenché par le webhook Fotostudio « paiement reçu » (à chaque paiement).
- **Création de la facture** dans le cœur métier via `POST /factures` (rattachement par `fotostudio_id`, type de facture : acompte / solde / produit / carte cadeau).
- **Marquage payée** via `PATCH /factures/{id}/payer` avec date et moyen de paiement.
- **Écritures comptables générées automatiquement** par le cœur (débit banque / crédit produit — mécanisme de F04) et **mise à jour des KPI**.
- **Idempotence** : un paiement Fotostudio déjà traité (webhook rejoué ou doublon) est ignoré sans erreur ni écriture en double.

## Capabilities

### New Capabilities

- `flux-facture-compta` : automatisation du traitement d'un paiement Fotostudio — création de la facture dans le cœur, marquage payée, génération automatique des écritures comptables et mise à jour des KPI, avec détection des paiements en double.

### Modified Capabilities

- Aucune.

## Impact

- **Hub** : nouveau flow Activepieces F2, exporté/versionné dans `hub/flows/`.
- **Cœur métier** : aucune modification du code — le flow consomme les endpoints `/factures` et `/factures/{id}/payer` de F04 (écritures auto et MAJ KPI déjà implémentées).
- **Fotostudio** : inchangé — le flow s'appuie sur son webhook « paiement reçu » et son identifiant de facture.
- **Impact aval** : alimente le calcul URSSAF (F05), les KPI (F06), le tableau de bord (F11) et le rappel chèque (F16, flow F7).
- **Conséquence métier** : l'Excel de suivi annuel n'a plus à être tenu à la main pour ces paiements.
