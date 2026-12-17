# Design — F06 : Module KPI : tableau de bord

## Context

F03 enregistre les demandes (statuts `recue`→`acceptee`/`refusee`) et F04 les paiements (statut `payee`, `date_paiement`) : les deux sources des KPI existent dans clarke. Ce change consolide ces données dans la table `kpis` (schéma A.1) et les restitue. Il remplace l'usage de l'outil KPI historique de Cécile pour la partie chiffres — l'outil existant reste la référence de comparaison pendant la recette. Références : annexe A.1 (table `kpis`), A.2 (`GET /kpi/dashboard`), A.3 (écran `/kpi`), A.6 (`kpi_service.py`).

## Goals / Non-Goals

**Goals**
- Chiffres du mois disponibles en ouvrant `/kpi`, sans ressaisie (fiche K).
- Comparaison N vs N-1 native sur tous les indicateurs.
- API `/kpi/dashboard` stable et consommable par F11 (tableau de bord unifié) et F16 (récap hebdo IA).
- Historique mensuel persisté dans `kpis` (horodaté, recalculable).

**Non-Goals**
- Pas d'alertes intelligentes ni de conseils (fiche K, partie « alertes » : traitée par le récap hebdo IA F16).
- Pas d'import des KPI historiques depuis l'Excel existant (la comparaison N-1 portera sur les données de clarke dès qu'elles existent ; un import peut être fait plus tard).
- Pas de graphiques autres que CA / demandes / conversion (périmètre A.3).

## Decisions

### Mise à jour à événement + recalcul idempotent
Le service KPI expose une fonction de recalcul du mois : appelée après chaque paiement (F04) et chaque création/modification de demande (F03), elle recalcule les indicateurs du mois concerné depuis les données sources et écrase la ligne `kpis` du mois (`calcule_at` horodaté). Recalcul plutôt qu'incrément : idempotent, auto-correctif (une demande changée de statut corrige le taux de conversion au prochain passage), et robuste aux rejeux du hub. **Alternative rejetée** : compteurs incrémentaux (toute correction ou événement perdu fausse définitivement la ligne).

### CA depuis les factures payées
Le CA du mois est calculé sur les factures au statut `payee`, au mois de `date_paiement` — cohérent avec les écritures F04 (encaissements) et avec le test du calendrier (« CA du mois calculé depuis factures payées »). La cohérence KPI ↔ écritures est donc structurelle, sans couplage de code : les deux se basent sur les paiements. **Alternative rejetée** : calcul depuis les écritures directement (double lecture possible en cas d'anomalie, une seule source suffit : la facture).

### Taux de conversion : `acceptee / reçues` du mois
Conformément au calendrier, le taux = demandes `acceptee` ÷ demandes reçues du mois ; `0` si aucune demande reçue. Les demandes `refusee` comptent au dénominateur (reçues), ce qui traduit le taux d'acceptation commerciale.

### Graphiques Chart.js côté client
Chart.js (libre, sans build) servi en local dans `app/static/` — aucune dépendance CDN en production (fiabilité, cohérence avec l'exigence sobriété). L'API retourne les données N et N-1 ; le navigateur rend les graphiques. **Alternative rejetée** : rendu des graphiques côté serveur (plus lourd, moins interactif pour changer de période).

### Période : `AAAA-MM`, validation stricte
Format validé (`422` sinon) ; mois sans données → zéros partout, l'écran affiche des graphiques vides propres (exigence explicite du calendrier).

## Risks / Trade-offs

- [Comparaison N-1 vide la première année d'exploitation] → Comportement assumé et affiché proprement (courbe N-1 absente) ; un import de l'historique Excel est possible ultérieurement sans changer les specs.
- [Événement manqué (crash au moment du paiement) laisse la ligne `kpis` stale] → Le recalcul est idempotent et peu coûteux : un recalcul de rattrapage du mois courant est déclenché à chaque consultation du dashboard (garantit la fraîcheur en lecture).
- [Deux écritures concurrentes de la même ligne mois] → SQLite sérialise les écritures ; opération upsert sur clé mois — pas de doublon possible.

## Migration Plan

1. Déployer en dev sur un jeu de factures/demandes de recette ; vérifier les chiffres contre l'Excel actuel de Cécile (validation du calendrier).
2. Aucune donnée migrée ; la table `kpis` se remplit à l'usage (et au recalcul du mois courant à chaque lecture).
3. Rollback : retour au tag précédent ; la table `kpis` peut être vidée sans perte (recalculable depuis factures/demandes).

## Open Questions

- Aucune.
