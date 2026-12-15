# Proposal — F17 : Recette globale + ajustements

> Change OpenSpec `f17-recette-globale` — Fonctionnalité **F17** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorité **S** (clôture du projet, Phase 4 — Rodage).

## Why

Les seize fonctionnalités précédentes (F01–F16) sont implémentées et recettées individuellement, mais le SI n'a jamais été éprouvé comme un tout : rien ne prouve encore que le cœur métier tient ses objectifs de performance, que les outils existants (Fotostudio, site WordPress) sont restés intacts, ni que Cécile dispose des livrables finaux prévus par le [cahier des charges](../../../documentation/cahier-des-charges.md) (manuel utilisateur, documentation technique, cahier de recette signé). F17 est la recette de clôture : 4 semaines de rodage avec rejeu de tous les cas de tests, ajustements, et production de la documentation livrable. C'est la condition du critère d'acceptation de la Phase 4 : « aucune régression sur les outils existants pendant 4 semaines », checklist signée par Cécile.

## What Changes

- **Rejeu complet des cas de tests F01–F16** sur l'environnement de recette, puis en prod, tous doivent passer (processus de recette, suivi dans le cahier de recette).
- **Checklist de non-régression en 10 points** (Fotostudio OK, site WordPress OK, envois de mails OK…) vérifiée pendant les 4 semaines de rodage.
- **Corrections de bugs et optimisations** issues des retours de Cécile pendant le rodage, sans changement de périmètre fonctionnel.
- **Mesures et garanties de performance** : temps de réponse API < 500 ms, chargement du tableau de bord < 2 s, aucun impact sur Fotostudio ni le site WordPress pendant la recette.
- **Finalisation de la documentation livrable** :
  - manuel utilisateur pour Cécile (md + HTML) : usage quotidien du cœur métier ;
  - documentation technique (md + HTML) : schéma de la base de données, architecture, procédures de déploiement, de sauvegarde et de restauration ;
  - cahier de recette signé (résultats des tests de chaque phase, signature de Cécile) ;
  - prompts et définitions d'outils de l'agent IA documentés, indépendamment du fournisseur.

## Capabilities

### New Capabilities

- `performance` : garanties mesurables de performance et de non-régression du SI en conditions de recette — temps de réponse API, chargement du tableau de bord, absence d'impact sur Fotostudio et le site WordPress.
- `documentation-livrable` : documentation finale livrée et versionnée — manuel utilisateur, documentation technique, cahier de recette signé, documentation des prompts et outils de l'agent IA.

### Modified Capabilities

- Aucune.

## Impact

- **Dépendances** : F01–F16 (matrice de dépendances du calendrier — F17 est le point de convergence final).
- **Code** : corrections ciblées dans `coeur-metier/` (API, tableau de bord), `hub/` et `agent-ia/` selon les retours de rodage ; pas de nouvelle fonctionnalité.
- **Documentation** : création de `docs/` (manuel utilisateur, doc technique, cahier de recette) dans l'arborescence du cahier des charges (annexe A.6), déclinaison HTML.
- **Fotostudio / site WordPress** : aucune modification — leur bon fonctionnement est un critère de non-régression à vérifier, pas un périmètre de changement.
- **Processus** : 4 semaines de rodage avec Cécile (rejeu des tests, ajustements), clôture par la signature du cahier de recette et l'archivage du change.
