# Proposal — F08 : Agent IA interchangeable (couche d'abstraction)

> Change OpenSpec `f08-agent-ia-interchangeable` — Fonctionnalité **F08** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (exigence transverse du [cahier des charges](../../../documentation/cahier-des-charges.md)).

## Why

L'exigence transverse « agent IA interchangeable » du cahier des charges impose qu'aucune dépendance fournisseur ne s'installe dans le SI : les automatisations (brouillons de réponse, relances, récaps) doivent pouvoir changer de modèle IA (Claude → Mistral → autre) sans toucher au code. Le hub est déployé (F07) mais aucune couche d'appel IA n'existe encore. Dépendance : **F07**.

## What Changes

- Mise en place d'une **couche d'abstraction d'appel aux LLM** (type LiteLLM ou équivalent), branchée derrière une API compatible OpenAI, appelable par les flows Activepieces.
- Configuration du fournisseur dans **`agent-ia/config.yaml`** (fournisseur, modèle, paramètres) : changer de fournisseur = changer ce fichier uniquement, sans modification de code.
- **Prompts versionnés** dans `agent-ia/prompts/` (annexe A.5), indépendants du fournisseur, avec templating des données métier.
- Chargement **dynamique du fournisseur** au démarrage/à la relecture de la configuration.
- Gestion des erreurs propre : fournisseur indisponible → erreur explicite ou fallback configuré, jamais de crash silencieux.

## Capabilities

### New Capabilities

- `agent-ia` : couche d'abstraction rendant l'agent IA interchangeable — configuration fournisseur centralisée, prompts versionnés indépendants du fournisseur, format de sortie stable quel que soit le modèle, erreurs et fallback maîtrisés.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : `agent-ia/` (couche d'abstraction, `config.yaml`, `prompts/`, `tools/` selon l'arborescence A.6).
- **Hub** : les flows Activepieces appelleront cette couche (d'abord pour tester, puis réellement en F09, F15, F16).
- **API clarke** : aucune modification — la couche consomme des données déjà exposées par les flows.
- **Dépendances FXX** : dépend de F07 ; débloque F09 (flow F1) et les flows F15/F16.
- **Coût** : clés d'API des fournisseurs en variables d'environnement ; abonnement chat + API au token déjà budgétés (cahier des charges).
