# Design — F03 : Module demandes (pipeline)

## Context

F02 a livré le référentiel clients et la mécanique CRUD/validation de clarke. Ce change ajoute la table `demandes` (schéma A.1) et son pipeline. Le statut initial d'une demande entrante est `recue` ; le flow F1 (CdC A.4, séquence A.8-1) la fera passer à `qualifiee` après génération du brouillon de réponse — ce change expose donc le changement de statut comme opération API première classe, sans imposer d'ordre strict entre statuts (les demandes Instagram se qualifient avant tout devis). Références : annexe A.1 (table `demandes`), A.2 (`POST /demandes`, `PATCH /demandes/{id}`), A.3 (écran `/demandes`), A.8 (séquence 1).

## Goals / Non-Goals

**Goals**
- Enregistrer une demande rattachée à un client F02, avec statuts et filtres conformes au schéma A.1.
- Pipeline visuel avec glisser-déposer, utilisable sur Mac comme sur iPhone.
- API exploitable par le hub (F09) : `POST /demandes` avec statut initial `recue`, `PATCH` de statut idempotent côté réseau.

**Non-Goals**
- Pas de génération de brouillon de réponse (agent IA, F08/F09).
- Pas de transformation demande → séance (table `seances`, hors périmètre v1 : Fotostudio reste l'outil de réservation).
- Pas d'envoi d'emails ni de connexion à Fotostudio dans ce change.

## Decisions

### Pas de transitions de statut imposées
Le pipeline est un référentiel visuel, pas une machine à états : Cécile peut faire passer une demande de `recue` à `refusee` sans passer par `devis_envoye` (ex. demande hors budget signalée au téléphone). Les valeurs autorisées sont validées (`422` sinon), l'ordre est libre. **Alternative rejetée** : transitions strictes `recue → qualifiee → devis_envoye → …` (frictions inutiles, contredit l'usage réel décrit en fiche C).

### `PATCH /demandes/{id}` accepte les champs modifiables
Statut, dates de réponse, contenu de la réponse envoyée — aligné sur l'annexe A.2 (`{statut: "acceptee"}`) mais étendu aux autres champs métier de la table A.1. La date de réponse est horodatée par le serveur au passage à `devis_envoye` si non fournie. **Alternative rejetée** : endpoint dédié `PATCH /demandes/{id}/statut` (une seule route, un seul schéma de validation).

### Glisser-déposer : drag & drop natif HTML5 + retour d'erreur
Pas de bibliothèque lourde : drag & drop natif (`dragstart`/`drop`) avec repli boutons flèches sur mobile/iPhone (le drag natif y est peu fiable). En cas d'échec du `PATCH`, la carte revient à sa position d'origine. **Alternative rejetée** : bibliothèque JS tierce (dépendance pour un besoin simple, exigence de sobriété).

### Filtrage côté serveur
Le filtre canal/type est passé en paramètre de l'API liste et appliqué en SQL, pas dans le navigateur — le hub et l'écran partagent le même comportement.

## Risks / Trade-offs

- [Drag & drop fragile sur iPhone] → Repli par boutons « avancer/reculer » sur petits écrans, testé en recette.
- [Demandes créées en double par le hub (F09, webhook rejoué)] → Clé d'unicité métier (client + canal + date_demande + contenu) posée dès ce change pour rendre les rejeux inoffensifs ; documentée pour F09.
- [Kanban surchargé en saison haute (colonnes longues à scroller)] → Colonne limitée à la période récente par défaut, filtres disponibles.

## Migration Plan

1. Déployer en dev avec quelques clients fictifs F02 ; rejouer 3 demandes réelles de Cécile (validation du calendrier).
2. Aucune donnée à migrer ; contrainte d'unicité posée par migration versionnée sur une table vide.
3. Rollback : retour au tag précédent ; pas de changement de schéma incompatible (la table `demandes` existe depuis F01).

## Open Questions

- Aucune.
