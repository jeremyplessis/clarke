# Design — F17 : Recette globale + ajustements

## Context

F01–F16 sont implémentés et recettés individuellement : cœur métier complet (base SQLite, API REST, modules clients/demandes/factures/compta/KPI/œuvres), hub Activepieces, agent IA interchangeable, 7 flows (demande site, facture→compta, planning hebdo, alertes RDV, relance 1 an, récap KPI, rappel chèque) et tableau de bord unifié. Le SI n'a jamais été éprouvé comme un tout sur une durée longue. Références : [calendrier d'implémentation](../../../documentation/calendrier-implementation.md) (section F17), [cahier des charges](../../../documentation/cahier-des-charges.md) (critères d'acceptation Phase 4, « Documentation livrable », annexes A.1, A.5, A.6, A.7).

## Goals / Non-Goals

**Goals**
- Prouver en conditions réelles (4 semaines) que le SI complet tient ses garanties : API < 500 ms, tableau de bord < 2 s, Fotostudio et site WordPress intacts.
- Corriger les écarts trouvés pendant le rodage sans dérive de périmètre (bugs et optimisations uniquement).
- Livrer la documentation finale complète et versionnée (manuel utilisateur, doc technique, cahier de recette signé, prompts/outils agent).

**Non-Goals**
- Aucune nouvelle fonctionnalité métier : une demande d'évolution notée pendant le rodage est consignée pour la feuille de route (migration C→B, modules ultérieurs), pas implémentée.
- Aucune refonte architecturale : les ajustements de performance restent dans le cadre posé par F01 (SQLite, FastAPI, Docker).
- Aucune modification de Fotostudio ni du site WordPress (hors flux déjà prévus par F09).

## Decisions

### Mesure de performance outillée, pas subjective
Les seuils (API < 500 ms, dashboard < 2 s) sont vérifiés par un script de mesure rejouable (appels HTTP chronométrés sur l'environnement de recette avec la copie anonymisée de la prod, plusieurs passes, médiane retenue), exécuté avant, pendant et après le rodage. **Alternative rejetée** : chronométrage manuel au navigateur (non reproductible, dépend du poste).

### Rodage de 4 semaines sur la prod, checklist hebdomadaire
Le rodage se fait sur l'environnement de production avec les données réelles (c'est le seul qui prouve l'anti-but du cahier des charges : « est-ce que ça fait gagner du temps à Cécile ? »). Chaque semaine de rodage se clôt par un point d'étape : rejeu de la checklist de non-régression en 10 points (Fotostudio OK, site OK, mails OK, flows exécutés, sauvegarde nocturne présente…), consignation des retours, corrections livrées en recette puis en prod. **Alternative rejetée** : rodage uniquement en recette (données anonymisées : ne révèle pas les vrais volumes ni les usages réels).

### Corrections par lots hebdomadaires
Les bugs et optimisations sont corrigés par petits lots livrés en fin de semaine de rodage (recette → prod), un change de suivi minimal par lot, plutôt qu'en continu. **Alternative rejetée** : correctifs à chaud au fil de l'eau (impossible de relier chaque correctif à un rejeu de tests et à une ligne du cahier de recette).

### Documentation générée depuis le dépôt, HTML produit à la volée
Manuel utilisateur et documentation technique vivent en Markdown dans `docs/` (arborescence A.6) ; la version HTML est générée à partir du Markdown (convertisseur statique, sans dépendance payante). Le schéma BDD documenté est contrôlé contre la base réelle (comparaison automatique tables/colonnes). **Alternative rejetée** : rédaction directe en HTML (double maintenance, dérive entre versions).

### Cahier de recette = artefact versionné et signé
Le cahier de recette consolide les résultats déjà produits par les recettes F01–F16 (données, attendu, obtenu), ajoute le rejeu global F17, la checklist de non-régression et la signature de Cécile (mention datée dans le document versionné + scan/PDF signé). **Alternative rejetée** : signature par echange d'e-mails (non archivable, non versionnée).

### Documentation des prompts/outils indépendante du fournisseur
Les prompts (A.5) et définitions d'outils MCP (F07/F08) sont déjà versionnés dans `agent-ia/` ; la documentation les décrit par rôle, entrées/sorties et flow d'origine, en citant les variables de configuration du fournisseur mais jamais un comportement propre à un modèle. **Alternative rejetée** : documentation par fournisseur (casse l'exigence d'interchangeabilité).

## Risks / Trade-offs

- [Écarts de performance détectés tardivement sur les vrais volumes] → Script de mesure exécuté dès le début du rodage sur la copie anonymisée, puis suivi hebdomadaire ; index SQLite et requêtes KPI identifiés comme leviers premiers d'optimisation.
- [Régression Fotostudio/WordPress non détectée immédiatement] → Checklist de non-régression hebdomadaire (10 points) + alertes existantes (F14/F16) : toute anomalie remontée par Cécile est consignée et qualifiée régression ou non avant correctif.
- [Dérive de périmètre pendant le rodage (demandes d'évolution)] → Toute demande hors bug/optimisation est consignée dans une liste « évolutions futures » et refusée pour F17 ; arbitrage au point hebdomadaire.
- [Documentation périme dès qu'un correctif touche le comportement] → Chaque lot de correctifs du rodage met à jour le manuel concerné ; vérification faite dans la ligne de tâche de chaque lot.
- [Signature de recette retardée par des bugs mineurs] → Le cahier de recette distingue bloqueurs (empêchent la signature) et non-bloquants (consignés avec engagement de correction post-clôture) ; critère décidé avec Cécile au premier point d'étape.

## Migration Plan

1. Exécuter le script de mesure de performance sur la recette avec copie anonymisée de la prod (état de référence avant rodage).
2. Basculer la prod sur la version candidate F01–F16 complète, exécuter le rejeu global des cas de tests F01–F16, ouvrir les 4 semaines de rodage.
3. Livrer les lots de correctifs hebdomadaires (recette → prod), rejeu des tests impactés après chaque lot.
4. Clôturer : checklist finale, cahier de recette signé, documentation livrée, archivage du change.
5. Rollback : procédure F01 inchangée (`docker-compose down && git checkout <tag> && docker-compose up -d`) ; aucun correctif du rodage ne modifie le schéma de base sans migration versionnée réversible.
