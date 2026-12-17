# Migrations de la base Clarke

- Une base **neuve** reçoit directement `db/schema.sql` (schéma complet) ; sa version (`PRAGMA user_version`) est fixée au numéro de la dernière migration.
- Pour faire évoluer le schéma : ajouter `NNNN_description.sql` (numéro sur 4 chiffres, croissant) **et** reporter la modification dans `db/schema.sql`.
- Au démarrage, Clarke applique dans l'ordre les migrations dont le numéro dépasse la version de la base. Une migration n'est jamais rejouée.
