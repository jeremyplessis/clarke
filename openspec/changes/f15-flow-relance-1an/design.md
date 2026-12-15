# Design — F15 : Flow F4, relance fidélisation « 1 an bébé »

## Context

La fiche I décrit le processus actuel : mails programmés dans Fotostudio, validés un par un par Cécile pour personnaliser prénom et civilité — avec des oublis. L'agent IA interchangeable est en place (F08, couche LiteLLM + `agent-ia/config.yaml`) et le flow F1 (F09) a déjà éprouvé la chaîne hub → cœur métier → agent IA → Fotostudio. Ce change ajoute le flow F4 de l'annexe A.4 et le prompt `relance-1an.md` de l'annexe A.5. Priorité W : opportunité commerciale, non bloquante.

## Goals / Non-Goals

**Goals**
- Mail de relance parti seul le jour du premier anniversaire, personnalisé (prénom parent, prénom bébé, civilité il/elle), avec l'offre tirage sous 3 mois.
- Sélection fiable des familles concernées : `date_naissance` = aujourd'hui − 1 an, clients sans date ignorés sans bruit.
- Idempotence : un anniversaire = un envoi maximum, même si le flow rejoue.

**Non-Goals**
- Pas de relances au-delà du premier anniversaire (autres anniversaires, newsletter) : hors périmètre v1.
- Pas de suivi des réservations résultant de l'offre (le tirage offert reste géré manuellement par Cécile dans Fotostudio).
- Pas de modification de Fotostudio : envoi via les connecteurs existants.

## Decisions

### Sélection des clients par le cœur métier, pas par le flow
Le flow appelle une API du cœur (clients dont `date_naissance` = date du jour − 1 an). Le cœur connaît la table `clients` (annexe A.1) et garantit un filtrage testable ; le flow reste de l'orchestration pure. **Alternative rejetée** : requête SQL embarquée dans Activepieces (non testable, logique métier hors dépôt versionné).

### Prompt `relance-1an.md` versionné, format annexe A.5
Le prompt suit le canevas de l'annexe A.5 (rôle, tâche, personnalisation `{{client.prenom}}`, `{{bebe.prenom}}`, `{{bebe.sexe}}`, contenu, ton, sortie « objet + corps »). Il vit dans `agent-ia/prompts/` et passe par la couche d'abstraction F08 : changer de fournisseur IA = changer `config.yaml`. Le sexe du bébé (pour « il/elle ») est lu depuis les données client/séance disponibles (notes ou fiche Fotostudio) ; à défaut, formulation neutre. **Alternative rejetée** : texte de mail figé sans IA (supprime la personnalisation, raison d'être du besoin).

### Envoi via le connecteur Fotostudio, Gmail en secours
Le mail part par le connecteur MCP Fotostudio (cohérent avec le process actuel : mails déjà programmés dans Fotostudio) ; Gmail reste le secours en cas d'indisponibilité. **Alternative rejetée** : SMTP dédié (un compte de plus à gérer pour un gain nul).

### Idempotence par marqueur d'envoi
Comme pour F14, un marqueur persistant côté cœur (client + date anniversaire déjà traitée) empêche tout double envoi si le cron rejoue ou redémarre. Le marqueur n'est posé qu'après envoi accepté, permettant une nouvelle tentative le lendemain en cas d'échec — la fenêtre d'opportunité de quelques jours reste acceptable pour une relance.

### Heure d'exécution 9h
Conforme à l'annexe A.4 : assez tôt pour arriver le matin, après la fenêtre de sauvegardes nocturnes ; l'envoi automatique suppose relation établie et offre liée à la prestation passée (cadre RGPD des exigences transverses).

## Risks / Trade-offs

- [Mail automatique qui partirait à une famille qui ne le souhaite pas] → Consentement/désinscription gérés via les réglages notifications du cœur et la conformité RGPD posée dès F01 ; Cécile reste alertée de chaque envoi (journal).
- [Données de personnalisation incomplètes (sexe du bébé absent)] → Formulation neutre par défaut, jamais de prénom erroné ; les champs manquants sont signalés dans le journal du flow.
- [Hallucination de l'agent IA sur l'offre] → Le prompt contraint strictement le contenu (offre tirage 3 mois, ton court) ; l'objet et le corps sont vérifiés par les cas de tests avant l'anniversaire réel.
- [Famille fêtant l'anniversaire un autre jour (naissance à 23h55, prématurés, etc.)] → La règle stricte « date exacte − 1 an » est celle du calendrier ; tolérance de quelques jours possible en paramètre du flow sans changement de spec.

## Migration Plan

1. Ajouter la migration du marqueur d'envoi (dev → recette), écrire le prompt `relance-1an.md` v1.0.
2. Créer le flow F4 dans Activepieces ; tester en recette avec 2 familles fictives (date_naissance = J−1 an, sexes différents) — critère CdC Phase 3.
3. Mise en prod après validation Cécile ; rollback : désactivation du flow F4 (aucun composant n'en dépend).

## Open Questions

- Aucune : le sourcing exact du sexe du bébé (notes client vs fiche Fotostudio) se règle à l'implémentation sans changer les specs — le comportement (civilité correcte ou neutre) est déjà spécifié.
