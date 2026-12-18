# Tasks — F03 : Module demandes (pipeline)

## 1. Schémas et base

- [x] 1.1 Étendre `app/schemas.py` (demande : `client_id` requis, énumérations `canal`/`type_seance`/`statut` du schéma A.1) — vérification : une demande sans client ou avec canal invalide est rejetée `422` dans un test automatisé
- [x] 1.2 Poser la clé d'unicité anti-doublon (client + canal + date_demande + contenu) via migration versionnée — vérification : deux POST identiques → le second est rejeté sans créer de doublon

## 2. API demandes

- [x] 2.1 Implémenter `POST /demandes` (statut initial `recue`, horodatage serveur de `date_demande` si absent) — vérification : test automatisé — demande créée avec un client existant apparaît avec le statut `recue`
- [x] 2.2 Implémenter `GET /demandes` filtrable par canal, type de séance et statut — vérification : test automatisé — les filtres combinés ne retournent que les demandes correspondantes
- [x] 2.3 Implémenter `PATCH /demandes/{id}` (statut libre parmi les valeurs autorisées, horodatage de `date_reponse` au passage à `devis_envoye`) — vérification : test automatisé de persistance (relecture = nouveau statut) et de rejet `422` sur statut inconnu
- [x] 2.4 Écrire `tests/test_demandes.py` reprenant les cas du calendrier (création liée à un client, changement de statut persisté, filtre par canal, demande sans client → erreur) — vérification : `pytest tests/test_demandes.py` passe

## 3. Écran /demandes (pipeline)

- [x] 3.1 Créer le pipeline en colonnes par statut (`recue`, `qualifiee`, `devis_envoye`, `acceptee`, `refusee`) avec cartes de demande (client, canal, type, date) — vérification : les demandes créées apparaissent dans la bonne colonne
- [x] 3.2 Implémenter le glisser-déposer HTML5 natif entre colonnes avec appel au changement de statut et retour à l'origine en cas d'erreur serveur — vérification : une carte déposée reste dans sa nouvelle colonne après rechargement de la page
- [x] 3.3 Ajouter le repli mobile (boutons avancer/reculer) utilisable sur iPhone — vérification : changement de statut possible depuis un écran étroit
- [x] 3.4 Ajouter les filtres canal et type de séance appliqués à toutes les colonnes — vérification : filtrer sur `instagram` vide les colonnes des autres canaux

## 4. Documentation

- [x] 4.1 Documenter les endpoints `/demandes` (payload du hub, valeurs de statut, codes d'erreur) dans la doc technique du dépôt — vérification : les exemples documentés s'exécutent tels quels

## Workflow follow-up

- Fournir à Cécile les cas de tests F03 (créer une demande liée à un client existant ; changer de statut → persistance OK ; filtrer par canal formulaire/instagram/whatsapp ; demande sans client → erreur) avec données de test et résultat attendu ; elle rejoue 3 demandes réelles dans le pipeline.
- Recette signée par Cécile.
- `openspec archive change f03-module-demandes`.
- Commit `feat: F03 module demandes (@F03)`.
