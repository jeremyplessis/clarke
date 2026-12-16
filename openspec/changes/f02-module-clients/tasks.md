# Tasks — F02 : Module clients (CRUD complet)

## 1. Schémas de validation et modèle

- [ ] 1.1 Étendre `app/schemas.py` avec les schémas de validation client (email `EmailStr`, énumérations `type`/`source` du schéma A.1, champs optionnels) — vérification : une entrée invalide est rejetée `422` avec le champ en cause dans un test automatisé
- [ ] 1.2 Ajouter les index SQLite sur `clients` (`nom`, `prenom`, `type`, `source`) via un script de migration versionné — vérification : la base de dev est migrée et la recherche reste rapide sur un jeu de 100 clients

## 2. API clients

- [ ] 2.1 Implémenter `POST /clients` et `GET /clients/{id}` (détail + historique demandes/séances/factures) — vérification : test automatisé création puis consultation du détail ; identifiant inexistant → `404`
- [ ] 2.2 Implémenter `GET /clients` paginé avec recherche `q` (nom/prénom, insensible à la casse) et filtres `type`/`source` combinables — vérification : test automatisé sur un jeu de clients, filtres combinés ne retournent que les correspondances
- [ ] 2.3 Implémenter `PATCH /clients/{id}` — vérification : test automatisé de mise à jour persistée (la relecture retourne la nouvelle valeur)
- [ ] 2.4 Implémenter `DELETE /clients/{id}` avec anonymisation en cascade des données personnelles rattachées et conservation des écritures comptables (design §Effacement RGPD) — vérification : test automatisé — client avec facture supprimé → `404` au détail, écritures intactes
- [ ] 2.5 Écrire `tests/test_clients.py` couvrant les cas du calendrier (création visible, recherche par nom, modification, suppression, email invalide → `422`, valeurs non autorisées → `422`) — vérification : `pytest tests/test_clients.py` passe

## 3. Écran /clients

- [ ] 3.1 Créer le template de l'écran `/clients` : liste, filtres type/source, champ de recherche, pagination, action « + Nouveau client » (annexe A.3) — vérification : la liste s'affiche avec les clients créés et les filtres restreignent l'affichage
- [ ] 3.2 Créer les vues détail et modification d'une fiche client (formulaire pré-rempli, messages d'erreur `422` affichés par champ) — vérification : modifier un client depuis l'écran met à jour la fiche visible
- [ ] 3.3 Implémenter la suppression depuis l'écran avec confirmation explicite indiquant le nombre de données rattachées — vérification : un client supprimé disparaît de la liste après confirmation
- [ ] 3.4 Vérifier la lisibilité de l'écran sur iPhone (responsive) — vérification : recherche et filtres utilisables sur un écran étroit

## 4. Documentation

- [ ] 4.1 Documenter les endpoints `/clients` (exemples de requêtes/réponses, codes d'erreur `422`/`404`) dans la doc technique du dépôt — vérification : les exemples documentés s'exécutent tels quels

## Workflow follow-up

- Fournir à Cécile les cas de tests F02 (créer un client → visible dans la liste ; rechercher par nom → filtrage OK ; modifier → MAJ OK ; supprimer → disparition ; email invalide → erreur 422) avec données de test et résultat attendu ; elle crée 5 clients fictifs et teste recherche et filtres.
- Recette signée par Cécile.
- `openspec archive change f02-module-clients`.
- Commit `feat: F02 module clients (@F02)`.
