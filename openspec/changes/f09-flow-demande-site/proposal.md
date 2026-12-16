# Proposal — F09 : Flow F1 — demande site → Fotostudio → KPI automatique

> Change OpenSpec `f09-flow-demande-site` — Fonctionnalité **F09** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** ([fiche C](../../../documentation/fiches-cas-utilisation/fiche-c.md) : moment métier « Qualifier, devis, rendez-vous »).

## Why

Aujourd'hui, une demande arrivant via le formulaire du site atterrit dans Fotostudio, puis Cécile ressaisit manuellement la demande dans son outil de suivi (fiche C : « la double saisie : Fotostudio d'un côté, l'outil KPI de l'autre »), et prépare une réponse à partir d'un modèle. C'est le point noir S le plus coûteux (~2 demandes/semaine, risque de perte de trace). Le hub (F07) et la couche agent IA (F08) sont prêts : ce change construit le flow F1 (annexe A.4) qui supprime la double saisie et fournit un brouillon de réponse prêt à relire. Dépendances : **F03** (module demandes), **F07** (hub), **F08** (agent IA).

## What Changes

- Construction du flow Activepieces **F1 `demande-site-to-kpi`** (annexe A.4, séquence A.8.1) déclenché par le webhook du site WordPress à chaque nouvelle demande.
- **Créer/mettre à jour le client** dans le cœur métier via l'API (rattachement par email ; mise à jour si le client existe déjà).
- **Création automatique de la demande** dans le cœur métier, statut « recue », canal « formulaire ».
- Appel à l'**agent IA** (prompt `demande-reponse.md` versionné) pour générer un **brouillon de réponse**.
- Dépôt du **brouillon dans Fotostudio** via le connecteur MCP, prêt à relire et envoyer ; la demande passe au statut « qualifiee » une fois le brouillon déposé.
- Gestion gracieuse des demandes incomplètes (sans email notamment).

## Capabilities

### New Capabilities

- `flux-demande-site` : automatisation de bout en bout du parcours d'une demande arrivant par le formulaire du site — création/mise à jour du client, enregistrement de la demande au statut « recue », génération du brouillon de réponse par l'agent IA et dépôt dans Fotostudio, sans intervention.

### Modified Capabilities

- Aucune.

## Impact

- **Hub** : nouveau flow Activepieces F1, exporté/versionné dans `hub/flows/`.
- **Cœur métier** : aucune modification du code — le flow consomme les endpoints `/clients` et `/demandes` de F02/F03 ; le passage « qualifiee » se fait par le `PATCH` de statut existant.
- **Outils externes** : site WordPress inchangé (webhook sortant existant) ; Fotostudio reçoit le brouillon via son connecteur MCP, sans modification de l'outil.
- **Agent IA** : le prompt `demande-reponse.md` (amorcé en F08) est finalisé ici.
- **Impact aval** : la saisie automatique alimente les KPI de F06 et le tableau de bord de F11 ; prépare la relance 1 an (F15).
