# Proposal — F12 : Module œuvres (photographie artistique)

> Change OpenSpec `f12-module-oeuvres` — Fonctionnalité **F12** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **W** ([fiche J](../../../documentation/fiches-cas-utilisation/fiche-j.md) : moment métier « Photographie artistique — collections, expositions, ventes d'œuvres »).

## Why

La comptabilité artiste de Cécile repose sur un vieux fichier Excel « avec des onglets en doublon, des formules cassées et des totaux qui ne correspondent plus — je ne fais plus confiance aux chiffres » (fiche J). Les ventes d'œuvres sont aujourd'hui non tracées (seule la facturation passe par Fotostudio) et le schéma de base (F01) prévoit déjà la table `oeuvres` sans qu'aucun module ne l'exploite. Les modules clients (F02) et factures/écritures (F04) sont prêts pour la rattacher. Dépendances : **F02** (clients), **F04** (factures + écritures auto).

## What Changes

- **CRUD œuvres** sur la table `oeuvres` : titre, description, prix HT, technique, date de création, statut (`disponible` / `reservee` / `vendue`), acheteur (client).
- Création de l'**écran `/oeuvres`** (annexe A.3) : collections, statut de chaque œuvre, ajout d'œuvre, passage à « vendue ».
- **Vente d'œuvre automatisée** : marquer une œuvre vendue génère automatiquement la facture de type « oeuvre » (numérotation `FAAAA-NNN` de F04) et les **écritures de la compta artiste** via le mécanisme existant de F04.
- **Export** de la liste des œuvres.

## Capabilities

### New Capabilities

- `oeuvres` : gestion du catalogue d'œuvres artistiques dans le cœur métier — création/modification/suppression, suivi du statut de chaque œuvre, écran dédié, et automatisation de la vente (facture de type « oeuvre » et écritures comptables générées automatiquement).

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `app/routes/oeuvres.py`, écran `/oeuvres`, réutilisation du service factures de F04.
- **Cœur métier** : la table `oeuvres` (créée vide en F01) devient fonctionnelle ; aucune modification des modules F02–F06.
- **Compta** : les ventes d'œuvres entrent dans la base unique (remplace l'Excel artiste pour le suivi des ventes) et alimentent le calcul URSSAF (F05) et les KPI (F06) au titre des factures payées.
- **Fotostudio** : inchangé — la facturation par Fotostudio peut continuer en parallèle ; le cœur trace la vente pour la compta artiste.
- **Hors périmètre** : la veille automatique des opportunités d'exposition (v1 du cahier des charges, plus tard).
