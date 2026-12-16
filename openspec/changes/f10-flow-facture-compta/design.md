# Design — F10 : Flow F2 — facture Fotostudio → compta automatique

## Context

Le module factures (F04) sait déjà créer une facture, générer les écritures au marquage payée et refuser un double paiement ; le hub (F07) est connecté à Fotostudio via MCP et peut recevoir ses webhooks. Ce change construit le flow F2 `facture-to-compta` (annexe A.4, séquence A.8.2) qui relie les deux : Fotostudio → `POST /factures` → `PATCH /factures/{id}/payer` → écritures auto + MAJ KPI. Aucune règle comptable nouvelle : le flow orchestre des mécanismes existants du cœur.

## Goals / Non-Goals

**Goals**
- Un paiement Fotostudio aboutit, sans intervention, à une facture payée, des écritures justes et des KPI à jour dans le cœur.
- Idempotence stricte vis-à-vis des webhooks Fotostudio (rejeux, doublons).
- Flow versionné dans `hub/flows/`, rejouable, erreurs tracées.

**Non-Goals**
- Aucun calcul comptable dans le hub (URSSAF, charges : F05, dans le cœur).
- Pas de gestion des chèques non déposés (rappel : F16 flow F7).
- Pas de création de facture dans Fotostudio (Fotostudio reste l'outil de facturation ; le cœur en est le miroir compta).
- Pas de création de client : le client doit exister dans le cœur (créé par F02 ou le flow F1).

## Decisions

### Orchestration dans Activepieces, comptabilité dans le cœur
Le flow enchaîne : webhook Fotostudio → `POST /factures` (statut `emise`, `fotostudio_id`, type `acompte|solde|produit|carte_cadeau`) → `PATCH /factures/{id}/payer` (date, moyen `virement|cheque|especes|cb`) ; le cœur génère lui-même les écritures (512 débit / 7xx crédit) et met à jour les KPI (séquence A.8.2). **Alternative rejetée** : générer les écritures côté hub (duplication de la logique de F04, risque d'incohérence avec les saisies manuelles).

### Idempotence par `fotostudio_id`
Le flow vérifie d'abord si une facture portant cet identifiant Fotostudio existe déjà dans le cœur : si oui et payée → ignoré (tracé) ; si oui et non payée → passage direct au marquage payée ; si non → création puis marquage. Le `fotostudio_id` est la clé naturelle du rattachement (champ prévu en A.1). **Alternative rejetée** : déduplication par numéro de facture (le numbering diffère entre Fotostudio et le cœur).

### Webhook Fotostudio comme déclencheur, MCP en secours
Déclencheur : webhook « paiement reçu » natif de Fotostudio (temps réel, déjà prévu par le cahier des charges). Le connecteur MCP reste disponible en secours pour un rattrapage manuel (ex. rattrapage des paiements survenus pendant un arrêt du hub). **Alternative rejetée** : scrutation périodique de Fotostudio via MCP (latence, appels inutiles).

### Erreurs tracées, données jamais à moitié saisies
Payload incomplet → branch « ignorer et tracer » ; l'étape « marquer payée » n'est exécutée que si la création a réussi : impossible d'avoir des écritures sans facture. Le paiement reste rejouable tant qu'aucune écriture n'a été générée.

## Risks / Trade-offs

- [Webhook Fotostudio non reçu (panne, file perdue)] → Rattrapage manuel documenté via MCP (recherche des paiements récents) ; le cas de test du calendrier (3 paiements simulés) vérifie le chemin nominal.
- [Client Fotostudio sans équivalent dans le cœur (paiement hors flow F1)] → Incident tracé et signalé ; rattachement du client dans le cœur puis rejeu du paiement.
- [Types de paiement Fotostudio non prévus (ex. nouveau moyen)] → Types du cœur bornés (`acompte|solde|produit|carte_cadeau|oeuvre`) ; incident tracé si le type reçu ne correspond pas.
- [Écritures compta faussées par un doublon] → Idempotence par `fotostudio_id` testée explicitement (cas de test 4 du calendrier).

## Migration Plan

1. Construire le flow en recette, simuler 3 paiements Fotostudio (acompte, solde, produit) et rejouer un doublon.
2. Activer en prod ; les paiements antérieurs à l'activation restent saisis manuellement (aucune reprise rétroactive en v1).
3. Rollback : désactiver le flow — retour à la saisie manuelle actuelle, aucune donnée à annuler.
