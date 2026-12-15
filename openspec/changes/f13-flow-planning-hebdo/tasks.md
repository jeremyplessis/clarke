# Tasks — F13 : Flow F3, planning hebdomadaire auto

## 1. Persistance du planning

- [ ] 1.1 Écrire la migration SQLite créant les tables `plannings` (une ligne par semaine, lundi ISO unique) et `taches_planning` (libellé, type `rdv|recurrente|manuelle`, date/heure, lien `seance_id`/`client_id` optionnel, état `faite`, contrainte d'unicité semaine+libellé+date) — vérification : la migration s'applique en dev et les tables sont listées par `sqlite3`
- [ ] 1.2 Écrire les modèles et schémas de validation correspondants — vérification : insertion d'un planning et d'une tâche via l'ORM OK, doublon rejeté
- [ ] 1.3 Mettre en place la définition des tâches récurrentes (table ou écran de saisie : libellé, périodicité) avec quelques tâches de test — vérification : les tâches récurrentes de test sont lues par le service de génération

## 2. API planning du cœur métier

- [ ] 2.1 Implémenter les endpoints de génération et lecture du planning (générer/régénérer une semaine de façon idempotente, lister les plannings, détail d'une semaine) — vérification : deux appels de génération pour la même semaine ne créent pas de doublon
- [ ] 2.2 Implémenter le cochage/décochage et l'ajout de tâches manuelles (état `faite` persisté, tâche manuelle rattachée à une semaine) — vérification : tâche cochée → rechargement → toujours cochée
- [ ] 2.3 Écrire les tests API du planning (génération idempotente, semaine sans RDV, cochage persistant, tâche manuelle) — vérification : `pytest tests/` passe

## 3. Flow F3 dans Activepieces

- [ ] 3.1 Créer le flow `planning-hebdo` (cron dimanche 20h) : récupération des RDV Fotostudio de la semaine suivante via le connecteur MCP, lecture des tâches récurrentes, appel de l'API de génération du cœur — vérification : déclenchement manuel du flow en recette génère le planning attendu
- [ ] 3.2 Gérer l'échec propre : Fotostudio indisponible → incident signalé à Cécile (notification + mail), planning partiel uniquement s'il n'existe pas déjà — vérification : test avec connecteur coupé, aucun RDV inventé, Cécile avertie
- [ ] 3.3 Exporter le flow dans `hub/flows/` — vérification : le fichier d'export versionné reflète le flow déployé en recette

## 4. Notifications

- [ ] 4.1 Enregistrer une notification « planning de la semaine » dans le cœur, visible dans la zone alertes du tableau de bord — vérification : après génération, la notification apparaît sur `/`
- [ ] 4.2 Envoyer le mail récapitulatif du planning (RDV + tâches de la semaine) via le connecteur mail du hub — vérification : mail reçu en recette avec le contenu de la semaine générée
- [ ] 4.3 Écrire les tests des notifications (présence appli + envoi mail) — vérification : `pytest tests/test_flows.py` passe

## 5. Écran /planning

- [ ] 5.1 Créer le template `planning.html` : planning de la semaine affiché (RDV + tâches), navigation entre semaines, responsive Mac/iPhone — vérification : la page s'affiche correctement sur les deux tailles d'écran
- [ ] 5.2 Implémenter le cochage/décochage depuis l'écran (requête asynchrone, retour visuel immédiat) — vérification : coche depuis l'iPhone → état visible depuis le Mac après rechargement
- [ ] 5.3 Implémenter l'ajout de tâche manuelle depuis l'écran — vérification : la tâche saisie apparaît dans la semaine choisie

## 6. Documentation

- [ ] 6.1 Documenter le flow F3 et l'écran `/planning` dans la doc technique (schéma des nouvelles tables, procédure de régénération manuelle) — vérification : un tiers comprend la chaîne cron → RDV → planning → notification en lisant la doc

## Workflow follow-up
- Fournir à Cécile les cas de tests F13 (4 dimanches consécutifs → planning généré ; RDV Fotostudio bien importés ; tâches récurrentes présentes ; cocher une tâche → persisté) avec données de test et résultat attendu.
- Recette signée par Cécile (critère CdC Phase 3 : 4 semaines consécutives OK).
- `openspec archive change f13-flow-planning-hebdo` après validation.
- Commit `feat: F13 flow planning hebdo (@F13)`.
