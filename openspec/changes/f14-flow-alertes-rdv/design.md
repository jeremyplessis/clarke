# Design — F14 : Flow F5, alertes RDV sur iPhone

## Context

Le planning hebdomadaire auto (F13) donne la vue d'ensemble du dimanche, mais ne prévient pas dans l'instant ; la fiche L identifie l'oubli de RDV comme le risque le plus coûteux (« je rate des rendez-vous »). Ce change ajoute le flow F5 de l'annexe A.4 : cron toutes les 15 minutes → RDV < 1h → push iPhone. Le hub Activepieces est en place (F07) ; les RDV Fotostudio sont déjà lus via le connecteur MCP (F11, F13). Écosystème 100 % Apple : pas d'application native iOS en v1 (hors périmètre), il faut donc un push universel.

## Goals / Non-Goals

**Goals**
- Une notification push reçue sur l'iPhone de Cécile moins d'une heure avant chaque RDV, avec type, heure, lieu et client.
- Exactement une notification par RDV (déduplication robuste, même si le cron détecte le RDV plusieurs fois).
- Brique de push open source/gratuit, auto-hébergeable, réutilisable par d'autres alertes (rappel chèque F16, incidents).

**Non-Goals**
- Pas de nouvelle application iOS native (hors périmètre v1).
- Pas de modification de Fotostudio ni de Google Agenda (ce flow ne remplace pas l'agenda, il le double en filet de sécurité).
- Pas d'alerte sur d'autres événements que les RDV (les autres alertes ont leurs propres flows).

## Decisions

### Flow F5 dans Activepieces, détection toutes les 15 minutes
Le cron `*/15` vit dans le hub, conformément à l'annexe A.4 et à l'exigence transverse « tâches planifiées confiées au hub ». La fenêtre < 1h garantit qu'au moins une exécution détecte chaque RDV même si une exécution échoue. **Alternative rejetée** : webhook Fotostudio à heure fixe (aucun webhook « 1h avant » garanti par Fotostudio ; le cron est indépendant des capacités du connecteur).

### Déduplication dans le cœur métier, pas dans le flow
Le flow appelle une API du cœur qui enregistre pour chaque RDV notifié un marqueur persistant (identifiant du RDV Fotostudio + horodatage d'envoi effectif). C'est le cœur qui répond « déjà notifié / à notifier », rendant l'idempotence indépendante des redémarrages d'Activepieces. **Alternative rejetée** : stockage d'état interne à Activepieces (perdu à l'export/import du flow, non testable via l'API du cœur).

### Push via ntfy auto-hébergé
ntfy (licence Apache-2.0) publie des notifications HTTP vers l'app iOS ntfy ; auto-hébergé sur le serveur du hub, il reste gratuit et open source — conforme à l'exigence transverse « open source et gratuit au maximum ». L'app ntfy iOS s'abonne au sujet `rdv` du serveur. **Alternatives rejetées** : Pushover (fermé, licence payante à vie unitaire) ; APNS direct (nécessite un compte développeur Apple payant et une app native) ; mail (pas assez immédiat pour une alerte < 1h).

### Contenu et périmètre de la détection
La détection lit les RDV Fotostudio à venir via le connecteur MCP (même source que F11/F13), filtre sur « commence dans moins de 60 minutes » et « statut planifié », et inclut type de séance, heure, lieu et client dans le push. RDV annulés/réalisés exclus.

### Rattrapage sur échec d'envoi
Le marqueur de notification n'est posé qu'après délivrance acceptée par le service push ; en cas d'échec, le RDV redevient éligible à l'exécution suivante (15 min plus tard), ce qui donne jusqu'à 3 tentatives dans la fenêtre < 1h.

## Risks / Trade-offs

- [Fenêtre < 1h : un RDV saisi à la dernière minute dans Fotostudio peut n'être détecté qu'une fois] → La fenêtre laissée (jusqu'à 4 exécutions) suffit en pratique ; le planning hebdo (F13) couvre les RDV connus à l'avance.
- [Dépendance à un service push supplémentaire] → Service léger conteneurisé avec le hub, surveillé par le healthcheck existant ; secours : sujet public ntfy.sh si le serveur est indisponible (documenté).
- [Notifications envahissantes si beaucoup de RDV rapprochés] → Une seule par RDV (dédup) ; volume réel d'une micro-entreprise : quelques RDV/semaine.
- [RDV modifié/déplacé dans Fotostudio] → Le marqueur suit l'identifiant Fotostudio du RDV : un RDV déplacé après notification n'est pas renotifié dans la fenêtre (comportement acceptable, le push initial reste exact sur l'heure connue à J-1h).

## Migration Plan

1. Déployer le service push (conteneur) avec le hub sur le serveur, configurer le sujet et les variables d'environnement ; aucune donnée existante impactée.
2. Ajouter la migration du marqueur de déduplication dans le cœur (dev → recette), créer le flow F5, tester avec un RDV fictif à 30 min en recette.
3. Mise en prod après validation Cécile ; rollback simple : désactivation du flow F5 dans Activepieces (aucun autre composant n'en dépend).

## Open Questions

- Aucune : le choix ntfy (et son éventuel secours Pushover) est arrêté ici ; seul l'habillage du push (titre, icône) pourra être ajusté avec Cécile sans changer les specs.
