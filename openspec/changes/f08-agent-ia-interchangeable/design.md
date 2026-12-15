# Design — F08 : Agent IA interchangeable (couche d'abstraction)

## Context

Le hub Activepieces est déployé (F07). Les flows à venir (F09, F15, F16) ont besoin d'un appel IA au comportement stable. Le cahier des charges pose l'exigence transverse : agent branché « via MCP / API compatible OpenAI », prompts et outils versionnés dans le dépôt, changement d'agent = changement de config. Références : annexe A.5 (prompts), A.6 (`agent-ia/`), critère de recette Phase 2 (« changement de fournisseur = changement de config uniquement »).

## Goals / Non-Goals

**Goals**
- Une couche d'abstraction unique (`agent-ia/`) appelable depuis Activepieces, testable indépendamment.
- `agent-ia/config.yaml` comme seule source du choix de fournisseur ; rechargement sans redéploiement de code.
- Prompts versionnés au format A.5, templating métier, format de sortie contractualisé par prompt.
- Erreurs explicites, fallback optionnel.

**Non-Goals**
- Aucun prompt métier final complet (les prompts `demande-reponse.md`, `relance-1an.md`, `recap-kpi.md` sont amorcés pour tester, finalisés par F09/F15/F16).
- Pas d'agent autonome avec outils complexes : la couche répond à des appels un bout à l'autre (prompt + données → texte).
- Pas de fine-tuning ni d'hébergement de modèle local.

## Decisions

### Couche d'abstraction type LiteLLM
LiteLLM fournit un format d'appel unifié (compatible OpenAI) vers Claude, Mistral et la plupart des fournisseurs, en Python comme le cœur. **Alternatives rejetées** : SDK natif par fournisseur (code à modifier à chaque changement, contraire à l'exigence) ; proxy SaaS type OpenRouter (dépendance externe payante) ; héberger un modèle local (qualité insuffisante, complexité).

### Configuration déclarative versionnée
`agent-ia/config.yaml` contient : fournisseur actif, modèle, paramètres (température, longueur max), fournisseur de secours éventuel. Les clés d'API restent en variables d'environnement, référencées par nom dans la config. Le changement de fournisseur se fait par édition du seul `config.yaml` (c'est le critère de recette Phase 2). **Alternative rejetée** : choisir le fournisseur par appel dans chaque flow (risque de dispersion, dépendance fournisseur dans les flows).

### Prompts versionnés dans le dépôt
Format A.5 (frontmatter `role`/`tâche`/`consignes`/`sortie` + placeholders `{{client.nom}}`…). Versionnés en git donc traçables, indépendants du fournisseur. Le format de sortie est déclaré dans le prompt et vérifié par le scénario « même prompt, deux fournisseurs ». **Alternative rejetée** : prompts éditables dans l'UI Activepieces (non versionnés, perte à la réinstallation du hub).

### Rechargement dynamique
La couche relit `config.yaml` à chaque appel (ou à intervalle court) : un changement de fournisseur s'applique sans redémarrage, testable immédiatement par Cécile.

### Fallback optionnel
Si le fournisseur actif échoue et qu'un fournisseur de secours est déclaré, l'appel est rejoué vers lui et l'événement tracé ; sinon erreur explicite. Coût : un douzième de complexité ; bénéfice : les automatisations ne s'arrêtent pas à la première panne fournisseur.

## Risks / Trade-offs

- [Divergence de qualité entre fournisseurs sur un même prompt] → Format de sortie contractualisé dans le prompt et testé sur les deux fournisseurs lors de la recette ; ajustement du prompt (versionné) si besoin.
- [Évolution des SDK/API fournisseurs] → Abstraction confinée dans `agent-ia/`, épingle de version, tests d'appel rejouables.
- [Coût API non surveillé] → Modèles légers privilégiés (budget ~20–50 €/an du cahier des charges), longueur max fixée dans la config, traçage des appels.
- [Prompts contenant des données personnelles envoyées à un fournisseur tiers] → RGPD : ne templater que les données strictement nécessaires au prompt, information des clients déjà prévue par le socle.

## Migration Plan

1. Développer la couche en dev avec deux fournisseurs de test, prompts d'essai.
2. Déployer en recette, brancher un appel de test depuis Activepieces.
3. Répliquer en prod ; aucun outil existant impacté ; aucun flux métier ne l'utilise encore (F09 le premier).
4. Rollback : la couche est additive ; la désactiver n'impacte rien d'autre.
