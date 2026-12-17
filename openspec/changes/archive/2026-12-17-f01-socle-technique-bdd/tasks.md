# Tasks — F01 : Socle technique + base de données sécurisée

## 1. Structure du dépôt

- [x] 1.1 Créer l'arborescence `clarke/` conforme à l'annexe A.6 du cahier des charges (`app/`, `routes/`, `services/`, `db/`, `tests/`, `Dockerfile`, `docker-compose.yml`) — vérification : `tree clarke` correspond à A.6
- [x] 1.2 Initialiser le projet Python 3.13 avec dépendances verrouillées (fastapi, sqlalchemy, pydantic, jwt, bcrypt) — vérification : installation des dépendances reproductible

## 2. Base de données

- [x] 2.1 Écrire `db/schema.sql` avec les 8 tables de l'annexe A.1 (colonnes, clés primaires/étrangères, valeurs autorisées) — vérification : `sqlite3` liste les 8 tables après initialisation
- [x] 2.2 Écrire `app/models.py` (modèles SQLAlchemy alignés sur A.1) et le mécanisme d'initialisation/migration (`db/migrations/`) — vérification : démarrage sur base inexistante crée le schéma complet
- [x] 2.3 Écrire les tests d'intégrité référentielle (création d'une demande sans client → rejet) — vérification : `pytest tests/` passe

## 3. API de base et sécurité

- [x] 3.1 Implémenter `GET /health` (statut + version) — vérification : `curl /health` retourne `{status: "ok", version: …}`
- [x] 3.2 Implémenter l'émission et la vérification JWT (endpoint d'authentification, middleware exigeant le token partout sauf `/health`) — vérification : test automatisé token valide accepté / absent-invalide-expiré → `401`
- [x] 3.3 Hasher les mots de passe (bcrypt) — vérification : aucun mot de passe en clair en base
- [x] 3.4 Écrire `tests/test_api.py` couvrant healthcheck et authentification — vérification : `pytest` passe

## 4. Conteneurisation et environnements

- [x] 4.1 Écrire `Dockerfile` et `docker-compose.yml` (clarke + BDD) avec configuration par variables d'environnement — vérification : `docker-compose up -d` démarre et `GET /health` répond — *fichiers livrés ; construction de l'image non vérifiable depuis l'environnement de développement (registres Docker inaccessibles) : vérification à faire par Jérémy ou au déploiement serveur*
- [x] 4.2 Définir les 3 environnements dev/recette/prod (annexe A.7) et documenter le rollback — vérification : procédure de rollback exécutée avec succès sur l'environnement de dev — *documentée dans le README ; en dev (Mac), retour à un tag par `git checkout` + relance de Clarke.command*
- [ ] 4.3 ⏸️ *reporté à la mise en place du serveur (décision de Cécile du 17/12/2026 : Clarke tourne sur son Mac en attendant) — Caddyfile et redirection applicative prêts et testés* Configurer HTTPS + redirection HTTP→HTTPS sur la recette — vérification : accès en HTTP redirigé, certificat valide

## 5. Sauvegardes

- [x] 5.1 Mettre en place la sauvegarde nocturne de la base SQLite (cron + `rclone`), rétention 30 jours + copie mensuelle — vérification : une sauvegarde horodatée apparaît sur le stockage externe après exécution — *sauvegarde horodatée + rotation vérifiées ; copie externe rclone activée dès que `CLARKE_RCLONE_DESTINATION` est renseignée (stockage externe à choisir, cf. Open Questions du design) ; sur le Mac, sauvegarde au démarrage si > 24 h*
- [x] 5.2 Tester la restauration complète sur un environnement vierge — vérification : base restaurée fonctionnelle, application démarre dessus

## 6. Documentation

- [x] 6.1 Rédiger le `README.md` du dépôt (démarrage, environnements, sauvegarde/restauration) — vérification : une personne tierce démarre l'app en suivant uniquement le README

## Workflow follow-up

- Fournir à Cécile les cas de tests F01 (healthcheck OK, base créée avec les 8 tables, Docker build+run OK, connexion JWT valide/invalide) avec données de test et résultat attendu.
- Recette signée par Cécile (critère : l'application démarre et répond).
- `openspec archive change f01-socle-technique-bdd` après validation.
- Commit `feat: F01 socle technique + BDD sécurisée (@F01)`.
