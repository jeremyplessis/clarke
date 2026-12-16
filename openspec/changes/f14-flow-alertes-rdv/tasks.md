# Tasks — F14 : Flow F5, alertes RDV sur iPhone

## 1. Service de push iPhone

- [ ] 1.1 Déployer le service push (conteneur ntfy) aux côtés du hub, avec sujet dédié aux RDV et variables d'environnement sécurisées — vérification : un push de test envoyé en ligne de commande arrive sur l'iPhone de recette
- [ ] 1.2 Installer l'app iOS correspondante sur l'iPhone de Cécile et l'abonner au sujet des RDV — vérification : les pushes de test sont reçus sur l'iPhone
- [ ] 1.3 Surveiller le service push via le healthcheck du hub — vérification : arrêt du conteneur → incident signalé

## 2. Déduplication dans le cœur métier

- [ ] 2.1 Écrire la migration SQLite du marqueur « RDV déjà notifié » (identifiant RDV Fotostudio unique + horodatage d'envoi effectif) — vérification : insertion d'un même identifiant deux fois → rejet par la contrainte d'unicité
- [ ] 2.2 Implémenter l'API de notification des RDV : vérifie le marqueur, enregistre « à notifier » avant envoi, ne confirme qu'après délivrance acceptée — vérification : test automatisé — même RDV présenté deux fois → une seule notification
- [ ] 2.3 Écrire les tests de déduplication (RDV déjà notifié ignoré, échec d'envoi → nouvelle tentative à l'exécution suivante) — vérification : `pytest tests/` passe

## 3. Flow F5 dans Activepieces

- [ ] 3.1 Créer le flow `alerte-rdv` (cron toutes les 15 minutes) : lecture des RDV Fotostudio via le connecteur MCP, filtrage « commence dans moins de 60 minutes » et « statut planifié », appel de l'API du cœur — vérification : avec un RDV fictif à 30 min, la détection le retourne ; avec un RDV à 2 h, elle ne le retourne pas
- [ ] 3.2 Envoyer le push avec type de séance, heure, lieu et client — vérification : notification reçue sur l'iPhone avec les quatre informations
- [ ] 3.3 Gérer proprement l'absence de RDV imminent (exécution silencieuse sans erreur) et l'indisponibilité de Fotostudio (journalisation, pas de crash) — vérification : exécution sans RDV → aucun push, aucune erreur
- [ ] 3.4 Exporter le flow dans `hub/flows/` — vérification : l'export versionné reflète le flow déployé en recette

## 4. Tests d'ensemble et documentation

- [ ] 4.1 Rejouer les cas de tests F14 en recette : RDV à 30 min → notif reçue ; RDV à 2 h → pas de notif ; RDV détecté sur plusieurs exécutions → une seule notif — vérification : les trois cas passent avec l'iPhone de recette
- [ ] 4.2 Documenter le flow F5, le service push et la procédure de secours dans la doc technique — vérification : un tiers peut re-déployer le service push et le flow en suivant la doc

## Workflow follow-up
- Fournir à Cécile les cas de tests F14 (RDV dans 30 min → notif reçue ; RDV dans 2 h → pas de notif ; notif reçue une seule fois par RDV) avec données de test et résultat attendu.
- Recette signée par Cécile (test avec un RDV fictif dans 30 min).
- `openspec archive change f14-flow-alertes-rdv` après validation.
- Commit `feat: F14 flow alertes RDV (@F14)`.
