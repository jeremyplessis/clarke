# Design — F11 : Écran tableau de bord unifié

## Context

Le cœur métier dispose de tous les modules de données (F02–F06) et le hub sait interroger Fotostudio via MCP (F07) ; les demandes arrivent désormais automatiquement (F09). La page d'accueil `/` reste celle posée par F01 (preuve de vie minimale). Ce change la remplace par le tableau de bord décrit en annexe A.3, répondant à la fiche K (« un endroit qui regroupe tous les chiffres »).

## Goals / Non-Goals

**Goals**
- Un écran `/` qui affiche : KPI du mois (F06), alertes du jour, prochains RDV Fotostudio, demandes en attente.
- Chaque information mène à son détail (facture, demande, RDV).
- Résilient : une source indisponible ne casse pas la page ; période sans données → état vide propre.
- Chargement < 2 s (critère F17).

**Non-Goals**
- Pas de nouveau calcul d'indicateur (F06 reste la source) ni de nouvel écran KPI (`/kpi` existe).
- Pas de génération d'alertes nouvelles : le tableau de bord expose les situations déjà détectables (factures « en_retard », demandes en attente, chèques anciens) ; les alertes complexes automatisées arrivent avec F16.
- Pas de notification push iPhone (F14) ni de planning hebdo (F13) : le tableau de bord en est le socle visuel.

## Decisions

### Rendu serveur + appels internes, RDV Fotostudio via proxy cœur
L'écran est rendu par le cœur (template HTML, annexe A.6) en agrégeant ses propres données (KPI, demandes, factures) par appels internes directs — pas de requêtes HTTP vers lui-même. Les RDV Fotostudio ne sont pas stockés dans le cœur (Fotostudio reste la référence des réservations) : le cœur les obtient via le hub (connecteur MCP Fotostudio), exposé comme un point d'entrée interne mis en cache court (ex. 5 min) pour tenir le temps de chargement. **Alternative rejetée** : appeler Activepieces depuis le navigateur (complexifie l'authentification, couplement UI/hub) ; répliquer les RDV dans SQLite (duplication, risque d'incohérence avec Fotostudio source de vérité).

### Alertes calculées à l'affichage, sans nouvelle table
Les alertes du jour sont dérivées à l'affichage des données existantes : factures au statut « en_retard », demandes « recue »/« qualifiee » anciennes, chèques payés non déposés depuis plus de 7 jours (même règle que le flow F7 de F16). Pas de table d'alertes en v1. **Alternative rejetée** : table d'alertes persistante (nécessite une mécanique de rafraîchissement, inutile pour un volume d'une micro-entreprise).

### Dégradation par zone
Chaque zone (KPI, alertes, RDV, demandes) est chargée indépendamment ; l'échec d'une zone affiche un message explicite dans cette zone seulement. Les RDV Fotostudio, source externe, sont la zone la plus exposée.

### Responsive léger
Même gabarit que les autres écrans du cœur (F02–F06) : grille CSS responsive, aucune dépendance applicative native — exigence « 100 % Apple » du cahier des charges.

## Risks / Trade-offs

- [Latence MCP Fotostudio dégradant le chargement] → Cache court côté cœur, zone RDV chargée en dernier, dégradation isolée ; critère F17 (< 2 s) vérifié ici dès F11.
- [Champs des RDV Fotostudio limités via MCP] → Affichage restreint aux informations disponibles (date/heure, type) ; enrichissement documenté comme improvement possible.
- [Règles d'alertes divergentes entre le tableau de bord (F11) et les flows F16] → Mêmes règles métier exprimées dans les specs des deux changes (retard, chèque > 7 jours) ; à l'implémentation, factoriser le calcul dans un service du cœur.
- [Page d'accueil dépendante de beaucoup de modules] → Zones indépendantes, tests par zone, page fonctionnelle même si Fotostudio est coupé.

## Migration Plan

1. Développer l'écran sur données internes (KPI, demandes, factures) en dev/recette.
2. Brancher la zone RDV Fotostudio via le hub, tester l'indisponibilité.
3. Remplacer la page d'accueil F01 par le tableau de bord en prod (l'ancienne page disparaît, `/health` et les autres écrans sont inchangés).
4. Rollback : retour au template d'accueil précédent (git checkout du tag) ; aucune donnée impactée.
