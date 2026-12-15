# Proposal — F03 : Module demandes (pipeline)

> Change OpenSpec `f03-module-demandes` — Fonctionnalité **F03** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (fiche C). Dépend de **F02** (module clients).

## Why

Aujourd'hui, chaque demande reçue via le formulaire du site doit être ressaisie à la main dans l'outil KPI après traitement dans Fotostudio — une double saisie pénible et risquée : sans suivi, Cécile perd la trace des demandes et de ses taux de conversion ([fiche C](../../../documentation/fiches-cas-utilisation/fiche-c.md)). Avec le référentiel clients de [F02](../f02-module-clients/) en place, ce change donne au cœur métier son outil de suivi des demandes, brique S du projet : c'est lui qui alimentera les KPI (F06), le flow site → Fotostudio → KPI (F09) et la relance 1 an bébé (F15).

## What Changes

- CRUD demandes sur la table `demandes` : création rattachée à un client existant, statut, canal, type de séance, contenu du message, dates (annexe A.1 du [cahier des charges](../../../documentation/cahier-des-charges.md)).
- Pipeline de statuts `recue → qualifiee → devis_envoye → acceptee | refusee`, modifiable via `PATCH /demandes/{id}` (annexe A.2).
- Écran `/demandes` : pipeline visuel en colonnes avec **glisser-déposer** pour changer de statut, filtre par canal (`formulaire | instagram | whatsapp | telephone`) et par type de séance (annexe A.3).
- Contrôle d'intégrité : création d'une demande sans client rattaché impossible (erreur).

## Capabilities

### New Capabilities

- `demandes` : suivi des demandes entrantes du cœur métier — enregistrement rattaché à un client, pipeline de statuts avec changement persisté, filtres par canal et type, écran pipeline avec glisser-déposer.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/demandes.py`, schémas de validation dans `app/schemas.py`, écran `/demandes` (templates + JS de glisser-déposer), tests.
- **API** : endpoints `POST /demandes`, `PATCH /demandes/{id}` et consultation, protégés par le JWT de F01 ; le hub Activepieces les appellera (flow F1, F09).
- **Dépendances** : F02 (le `client_id` d'une demande référence le référentiel clients) ; conditionne F06 (taux de conversion) et F09 (saisie automatique).
- **Non impacté** : Fotostudio et le site WordPress restent inchangés.
