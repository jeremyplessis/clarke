# Proposal — F15 : Flow F4, relance fidélisation « 1 an bébé »

> Change OpenSpec `f15-flow-relance-1an` — Fonctionnalité **F15** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **W** (fiche I). Phase 3 (tâches planifiées).

## Why

La fidélisation par le mail « 1 an du bébé » est aujourd'hui semi-manuelle : les mails sont programmés dans Fotostudio, mais Cécile doit les valider un par un pour personnaliser prénom et civilité — et elle en oublie parfois, perdant une opportunité commerciale ([fiche I](../../../documentation/fiches-cas-utilisation/fiche-i.md)). L'agent IA interchangeable (F08) et le flux demande déjà automatisé (F09) sont en place : il ne reste qu'à brancher le flow F4 du cahier des charges ([annexe A.4](../../../documentation/cahier-des-charges.md)) pour que la relance parte toute seule, personnalisée. C'est un critère de recette de la Phase 3 (« 2 familles fictives, mails reçus personnalisés »).

## What Changes

- Nouveau flow Activepieces **F4 `relance-1an`** : cron **quotidien à 9h**, recherche des clients dont la date de naissance vaut exactement « aujourd'hui moins 1 an » (premier anniversaire du bébé).
- Pour chaque famille trouvée : appel de l'**agent IA** avec le prompt versionné **`agent-ia/prompts/relance-1an.md`** (annexe A.5) pour générer un mail personnalisé — prénom du bébé, civilité adaptée (il/elle), rappel de la séance nouveau-né, **offre d'un tirage si séance réservée dans les 3 mois**.
- **Envoi automatique** du mail via Fotostudio/Gmail, sans validation manuelle de Cécile.
- Les clients sans date de naissance renseignée MUST être ignorés (aucun envoi, aucune erreur).

## Capabilities

### New Capabilities

- `relance-fidelisation` : détection quotidienne des bébés fêtant leur premier anniversaire et envoi automatique d'un mail de relance personnalisé (prénom, civilité) avec offre de tirage sous 3 mois, via l'agent IA et Fotostudio/Gmail.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : flow F4 exporté dans `hub/flows/`, prompt `agent-ia/prompts/relance-1an.md` versionné, endpoint de sélection des clients anniversaires dans le cœur métier.
- **Dépendances** : F08 (agent IA interchangeable, couche d'abstraction) et F09 (patterns d'appels hub → cœur → Fotostudio déjà éprouvés) — matrice de dépendances du calendrier.
- **Systèmes externes** : Fotostudio/Gmail en écriture (envoi du mail) ; le site WordPress n'est pas concerné.
- **RGPD** : envoi automatique de mail à des clients existants (relation établie, offre liée à la prestation passée) ; information des clients déjà couverte par les exigences transverses.
