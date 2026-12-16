# Design — F16 : Flows F6 + F7, récap KPI hebdo et rappel chèque

## Context

Ce change clôt la Phase 3 avec les deux derniers flows planifiés de l'annexe A.4. Le module KPI (F06) expose `GET /kpi/dashboard?periode=AAAA-MM` ; les écritures sont alimentées automatiquement par les paiements Fotostudio (F10) ; l'agent IA interchangeable (F08, `agent-ia/config.yaml`) est opérationnel avec les prompts versionnés de l'annexe A.5. La fiche K demande des « alertes intelligentes » et une action concrète chaque semaine ; la fiche D identifie l'oubli de dépôt de chèque comme un risque financier (priorité S). Aucun système externe n'est modifié : les deux flows ne lisent que le cœur métier et envoient des mails via le connecteur existant.

## Goals / Non-Goals

**Goals**
- Un mail de récap KPI chaque lundi 8h, court et structuré (3 sections max), avec alerte prioritaire si CA en baisse > 20 % et une action concrète suggérée.
- Un rappel quotidien (10h) pour chaque chèque encaissé depuis plus de 7 jours et non déposé, cessant dès que Cécile marque le dépôt.
- Deux flows idempotents et journalisés, réutilisant les briques existantes (KPI, agent IA, notifications, mail).

**Non-Goals**
- Pas de nouveau calcul de KPI : le flow F6 consomme le dashboard existant (F06), il ne recalcule rien.
- Pas de détection automatique du dépôt en banque (rapprochement bancaire) : le dépôt est une action physique de Cécile, marquée manuellement.
- Pas d'envoi du récap à d'autres destinataires ni d'autres périodicités (mensuel) : hebdo uniquement.

## Decisions

### Flow F6 : les chiffres viennent du cœur, le texte de l'IA
Le flow lit `GET /kpi/dashboard` du mois en cours puis appelle l'agent IA avec le prompt `recap-kpi.md` (canevas annexe A.5 : données `{{kpi.*}}`, consigne d'alerte prioritaire si baisse > 20 %, 1 action concrète, sortie mail 3 sections max). La règle des 20 % est aussi vérifiée côté flow (données déterministes) : l'alerte prioritaire est insérée en tête du mail même si l'IA la formule à sa façon — les chiffres restent ceux du dashboard, jamais recalculés. **Alternative rejetée** : laisser l'IA décider seule de l'alerte (risque d'incohérence sur un seuil métier chiffré).

### Prompt `recap-kpi.md` versionné, fournisseur interchangeable
Même mécanisme que F15 : prompt dans `agent-ia/prompts/`, passage par la couche d'abstraction F08 ; changer de fournisseur = changer `config.yaml`. En cas d'indisponibilité de l'IA, nouvelle tentative dans la matinée puis signalement via la notification appli. **Alternative rejetée** : mail de chiffres bruts sans IA (ne répond pas au besoin « dites-moi ce qui ne va pas » de la fiche K).

### Comparaison au même stade du mois
La baisse de CA se compare à rythme comparable (cumul à date du mois en cours vs cumul au même jour du mois précédent), pour éviter les fausses alertes en début de mois. Le seuil (> 20 % de baisse) et la comparaison sont ceux du calendrier et du prompt v1.0.

### Flow F7 : sélection par le cœur, marqueur de dépôt sur la facture
La sélection des chèques en retard est un endpoint du cœur (factures `statut=payee`, `moyen_paiement=cheque`, `date_paiement` < aujourd'hui − 7 jours, non déposées) : logique métier testable, le flow reste de l'orchestration. Le dépôt est marqué par un champ dédié (date de dépôt en banque) posé depuis l'écran des factures — aucun état de statut existant n'est détourné. **Alternative rejetée** : marquer le chèque via un libellé d'écriture (fragile, dépend de la saisie) ; rapprochement bancaire automatique (hors périmètre v1, aucun flux bancaire branché).

### Notifications réutilisées
Rappel chèque : notification appli (zone alertes du tableau de bord, même mécanisme que F13/F15) + mail. Récap KPI : mail uniquement (c'est déjà une consultation hebdo, pas une alerte à traiter dans l'instant) — la notification appli n'est posée qu'en cas d'échec d'envoi.

## Risks / Trade-offs

- [Seuil de baisse de 20 % basé sur un cumul partiel en cours de mois] → Comparaison à date équivalente ; le seuil reste un paramètre du prompt vérifiable, ajustable sans changement de spec.
- [Alerte IA trop vague ou trop verbeuse] → Contraintes du prompt (3 sections max, 1 action) + revue du premier récap par Cécile lors de la recette (critère : « valide le format »).
- [Rappel chèque répété chaque jour = irritation] → C'est le comportement voulu (rappel persistant jusqu'à dépôt), mais limité aux chèques réellement en retard > 7 jours ; la fréquence réelle est faible (micro-entreprise).
- [Champ de dépôt oublié lors du développement des factures] → Migration versionnée + mise à jour de l'écran factures dans ce change ; le rappel cesse dès la date de dépôt renseignée.

## Migration Plan

1. Ajouter la migration (champ date de dépôt en banque sur les factures) en dev puis recette ; aucun impact sur les données existantes (valeur absente = non déposé).
2. Écrire le prompt `recap-kpi.md` v1.0, créer les flows F6 et F7 dans Activepieces, tester en recette (récap simulé un lundi, chèque fictif à J−8).
3. Mettre en prod après recette Cécile ; rollback : désactivation des flows F6/F7 dans Activepieces, aucun autre composant n'en dépend.

## Open Questions

- Aucune : le canal et le format du récap (mail) sont ceux du calendrier ; seul le ton du prompt sera ajusté avec Cécile après le premier envoi réel, sans changement de spec.
