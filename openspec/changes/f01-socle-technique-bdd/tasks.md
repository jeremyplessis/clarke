# Tasks — F01 : Socle technique + base de données sécurisée

## 1. Structure du dépôt

- [ ] 1.1 Créer l'arborescence `coeur-metier/` conforme à l'annexe A.6 du cahier des charges (`app/`, `routes/`, `services/`, `db/`, `tests/`, `Dockerfile`, `docker-compose.yml`) — vérification : `tree coeur-metier` correspond à A.6
- [ ] 1.2 Initialiser le projet Python 3.13 avec dépendances verrouillées (fastapi, sqlalchemy, pydantic, jwt, bcrypt) — vérification : installation des dépendances reproductible

## 2. Base de données

- [ ] 2.1 Écrire `db/schema.sql` avec les 8 tables de l'annexe A.1 (colonnes, clés primaires/étrangères, valeurs autorisées) — vérification : `sqlite3` liste les 8 tables après initialisation
- [ ] 2.2 Écrire `app/models.py` (modèles SQLAlchemy alignés sur A.1) et le mécanisme d'initialisation/migration (`db/migrations/`) — vérification : démarrage sur base inexistante crée le schéma complet
- [ ] 2.3 Écrire les tests d'intégrité référentielle (création d'une demande sans client → rejet) — vérification : `pytest tests/` passe

## 3. API de base et sécurité

- [ ] 3.1 Implémenter `GET /health` (statut + version) — vérification : `curl /health` retourne `{status: "ok", version: …}`
- [ ] 3.2 Implémenter l'émission et la vérification JWT (endpoint d'authentification, middleware exigeant le token partout sauf `/health`) — vérification : test automatisé token valide accepté / absent-invalide-expiré → `401`
- [ ] 3.3 Hasher les mots de passe (bcrypt) — vérification : aucun mot de passe en clair en base
- [ ] 3.4 Écrire `tests/test_api.py` couvrant healthcheck et authentification — vérification : `pytest` passe

## 4. Conteneurisation et environnements

- [ ] 4.1 Écrire `Dockerfile` et `docker-compose.yml` (cœur + BDD) avec configuration par variables d'environnement — vérification : `docker-compose up -d` démarre et `GET /health` répond
- [ ] 4.2 Définir les 3 environnements dev/recette/prod (annexe A.7) et documenter le rollback — vérification : procédure de rollback exécutée avec succès sur l'environnement de dev
- [ ] 4.3 Configurer HTTPS + redirection HTTP→HTTPS sur la recette — vérification : accès en HTTP redirigé, certificat valide

## 5. Sauvegardes

- [ ] 5.1 Mettre en place la sauvegarde nocturne de la base SQLite (cron + `rclone`), rétention 30 jours + copie mensuelle — vérification : une sauvegarde horodatée apparaît sur le stockage externe après exécution
- [ ] 5.2 Tester la restauration complète sur un environnement vierge — vérification : base restaurée fonctionnelle, application démarre dessus

## 6. Documentation

- [ ] 6.1 Rédiger le `README.md` du dépôt (démarrage, environnements, sauvegarde/restauration) — vérification : une personne tierce démarre l'app en suivant uniquement le README

## Workflow follow-up

- Fournir à Cécile les cas de tests F01 (healthcheck OK, base créée avec les 8 tables, Docker build+run OK, connexion JWT valide/invalide) avec données de test et résultat attendu.
- Recette signée par Cécile (critère : l'application démarre et répond).
- `openspec archive change f01-socle-technique-bdd` après validation.
- Commit `feat: F01 socle technique + BDD sécurisée (@F01)`.
