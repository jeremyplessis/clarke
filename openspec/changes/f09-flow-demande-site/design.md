# Design — F09 : Flow F1 — demande site → Fotostudio → KPI automatique

## Context

Le cœur métier expose les endpoints `/clients` et `/demandes` (F02/F03), le hub est déployé avec ses connecteurs MCP Fotostudio et WordPress (F07), la couche agent IA est interchangeable et testée (F08). Ce change construit le flow F1 `demande-site-to-kpi` décrit en annexe A.4 et séquence A.8.1. Aucune modification du cœur, de Fotostudio ni du site : le flow orchestre des appels existants.

## Goals / Non-Goals

**Goals**
- Une demande du formulaire devient, sans intervention : client à jour + demande « recue » dans le cœur + brouillon IA déposé dans Fotostudio + statut « qualifiee ».
- Le flow est versionné (export dans `hub/flows/`) et rejouable.
- Les échecs (sans email, Fotostudio injoignable) sont tracés et non bloquants.

**Non-Goals**
- Pas d'envoi automatique du mail au prospect : Cécile relit et envoie (fiche C : « brouillon prêt à relire et envoyer »).
- Pas de traitement des canaux instagram/whatsapp (champ possible en BDD, mais le flow F1 ne couvre que le formulaire du site).
- Pas de génération de devis ni de gestion des RDV (moments métier suivants).

## Decisions

### Orchestration dans Activepieces (flow F1), logique métier dans le cœur
Activepieces enchaîne : webhook → `POST /clients` (créer/MAJ) → `POST /demandes` (statut `recue`, canal `formulaire`) → appel couche agent-ia (prompt `demande-reponse.md`) → dépôt brouillon Fotostudio via MCP → `PATCH /demandes/{id}` statut `qualifiee` (séquence A.8.1). Le hub n'embarque aucune règle métier : validation et statuts restent dans le cœur. **Alternative rejetée** : déplacer l'orchestration dans le cœur (perd la visibilité/modifiabilité des flows par Cécile dans Activepieces, et le cron/webhook natif du hub).

### Rattachement client par email
La clé de rapprochement est l'email : le flow cherche d'abord le client par email (`GET /clients` filtré) et ne crée une fiche que si aucun résultat. C'est le seul identifiant stable fourni par le formulaire. **Alternative rejetée** : rapprochement par nom/prénom (homonymies, saisies variables).

### Brouillon déposé dans Fotostudio, jamais envoyé
Fotostudio reste l'outil de facturation/galeries et la messagerie avec le client (cahier des charges §6) ; le brouillon y est déposé en statut « brouillon » pour relecture. Cohérent avec la fiche C (le mail du prospect atterrit dans Fotostudio aujourd'hui) et avec la réponse n°4 de l'exception « réponse non reçue » : Cécile garde la main. **Alternative rejetée** : envoi direct via Gmail (perd la validation humaine, risque de mail incohérent avec le ton métier).

### Statut « qualifiee » après dépôt du brouillon
La séquence A.8.1 se termine par `PATCH statut=qualifiee` : le pipeline F03 reflète ainsi la réalité — la demande a été traitée et qualifiée par un brouillon en attente d'envoi. La réponse envoyée (`reponse_envoyee`, `date_reponse`) reste saisie par Cécile à l'envoi réel.

### Gestion d'erreurs par branche conditionnelle
Chaque étape du flow vérifie le résultat de la précédente : payload sans email → branche « ignorer et tracer » ; échec MCP Fotostudio → l'incident est tracé et la demande reste « recue » (pas de statut mensonger). **Alternative rejetée** : erreurs silencieuses (reproduirait le risque actuel « je ne vois pas la demande »).

## Risks / Trade-offs

- [Payload du formulaire qui évolue (nouveau champ, renommage)] → Le flow valide les champs attendus et trace un incident lisible si le payload est incomplet ; contrat de payload documenté dans `hub/flows/`.
- [Brouillon IA de mauvaise qualité ou hors ton] → Prompt versionné itérable sans redéploiement de code (F08) ; Cécile relit avant envoi ; consignes strictes (max 5 phrases, pas de prix).
- [Doublons clients si deux emails pour une même personne] → Rattachement email uniquement en v1 ; fusion manuelle possible via l'écran `/clients` de F02 ; amélioration documentée pour plus tard.
- [Fotostudio indisponible au moment du dépôt] → Demande conservée « recue » dans le cœur (rien n'est perdu), incident tracé, rejeu manuel du flow possible.

## Migration Plan

1. Construire le flow en recette avec des demandes fictives, connecteurs MCP en recette.
2. Valider les 5 demandes fictives de bout en bout (critère Phase 2), puis activer en prod.
3. Aucune donnée migrée ; les demandes antérieures restent saisies manuellement.
4. Rollback : désactiver le flow F1 — retour immédiat au processus manuel actuel, sans perte de données.
