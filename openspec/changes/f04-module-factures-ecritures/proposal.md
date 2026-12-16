# Proposal — F04 : Module factures + génération d'écritures automatiques

> Change OpenSpec `f04-module-factures-ecritures` — Fonctionnalité **F04** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (fiche D). Dépend de **F02** (module clients).

## Why

Chaque paiement reçu déclenche aujourd'hui une chaîne entièrement manuelle : marquer la facture « réglée » dans Fotostudio, la télécharger, l'imprimer, la ressaisir dans l'Excel de suivi, saisir l'opération dans les comptes, classer les papiers ([fiche D](../../../documentation/fiches-cas-utilisation/fiche-d.md)). Oublier une saisie fausse tout le suivi financier. Ce change automatise le cœur de cette chaîne : dès qu'un paiement est signalé, la facture passe au statut « payée » et les écritures comptables (débit banque / crédit produit) sont générées sans aucune saisie — c'est le critère de recette Phase 1 du [cahier des charges](../../../documentation/cahier-des-charges.md) (3 factures réelles : acompte, solde, carte cadeau).

## What Changes

- CRUD factures sur la table `factures` : client, séance, type (`acompte | solde | produit | carte_cadeau | oeuvre`), montants HT/TVA/TTC, statut (`emise | payee | en_retard | annulee`), moyen de paiement, identifiant Fotostudio (annexe A.1).
- Numérotation séquentielle automatique `FAAAA-NNN` (ex. `F2027-001`), **sans trou**.
- Endpoint `PATCH /factures/{id}/payer` : passe la facture au statut `payee`, enregistre la date et le moyen de paiement, et **génère automatiquement les écritures** (débit compte `512` banque / crédit compte `7xx` produit) dans la table `ecritures` (annexe A.2, séquence A.8-2).
- Refus du **double paiement** avec erreur explicite.
- Écran `/factures` : liste avec statut (payée / en retard), lien vers Fotostudio, action « marquer payée » (annexe A.3).

## Capabilities

### New Capabilities

- `factures` : facturation du cœur métier — création numérotée sans trou, marquage payée générant les écritures comptables débit banque / crédit produit, refus du double paiement, écran de suivi.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/factures.py`, `app/services/compta_service.py` (génération des écritures), `app/services/facture_service.py` (numérotation), écran `/factures`, tests.
- **API** : endpoints `/factures` et `/factures/{id}/payer` (annexe A.2) ; le flow Fotostudio → compta (F10) les appellera.
- **Dépendances** : F02 (le `client_id` référence le référentiel clients) ; conditionne F05 (URSSAF et charges calculées depuis les écritures), F06 (KPI alimentés par les paiements) et F12 (factures type `oeuvre`).
- **Non impacté** : Fotostudio reste l'outil de facturation client (PDF, encaissement) ; le cœur en est le miroitier comptable.
