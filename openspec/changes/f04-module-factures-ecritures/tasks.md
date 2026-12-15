# Tasks — F04 : Module factures + génération d'écritures automatiques

## 1. Schémas et comptes

- [ ] 1.1 Étendre `app/schemas.py` (facture : `client_id` requis, énumérations `type`/`statut`/`moyen_paiement` du schéma A.1, montants en centimes) — vérification : facture sans client ou type invalide rejetée `422` dans un test automatisé
- [ ] 1.2 Vérifier/compléter les comptes comptables `512` (banque) et `7xx` (produit) en base via migration versionnée — vérification : les comptes requis existent et sont libellés

## 2. Numérotation et création

- [ ] 2.1 Implémenter la numérotation `FAAAA-NNN` dans `app/services/facture_service.py` (séquence annuelle, attribution transactionnelle) — vérification : test automatisé — 3 créations la même année → `F2027-001/002/003` sans trou, nouvelle année → `001`
- [ ] 2.2 Implémenter `POST /factures` (statut initial `emise`, `fotostudio_id` optionnel avec réutilisation idempotente si déjà connu) — vérification : deux POST avec le même `fotostudio_id` retournent la même facture

## 3. Paiement et écritures

- [ ] 3.1 Implémenter `PATCH /factures/{id}/payer` dans `app/routes/factures.py` : transaction unique statut `payee` + `date_paiement` + `moyen_paiement` — vérification : test automatisé — relecture de la facture payée retourne date et moyen
- [ ] 3.2 Implémenter la génération d'écritures dans `app/services/compta_service.py` (débit `512`, crédit `7xx`, rattachées à la facture, catégories `banque`/`vente`) dans la même transaction — vérification : test automatisé — après paiement, les écritures existent et le solde du compte `512` augmente du montant encaissé
- [ ] 3.3 Refuser le double paiement : `PATCH /payer` sur facture `payee` → `409` sans écriture ; sur facture `annulee` → refus — vérification : test automatisé — écritures inchangées après tentative
- [ ] 3.4 Écrire `tests/test_compta.py` reprenant les cas du calendrier (facture acompte payée → écritures ; statut + date MAJ ; numérotation sans trou ; double paiement → erreur ; solde banque correct) — vérification : `pytest tests/test_compta.py` passe

## 4. Écran /factures

- [ ] 4.1 Créer l'écran `/factures` : liste avec statut, filtre par statut, lien Fotostudio, montant — vérification : les factures créées s'affichent avec le bon statut
- [ ] 4.2 Ajouter l'action « marquer payée » (date + moyen de paiement) et le calcul à l'affichage du statut `en_retard` — vérification : marquer une facture payée depuis l'écran la fait passer en colonne/.statut `payee` après rafraîchissement
- [ ] 4.3 Vérifier la lisibilité de l'écran sur iPhone — vérification : filtres et action payée utilisables sur écran étroit

## 5. Documentation

- [ ] 5.1 Documenter les endpoints `/factures` et `/factures/{id}/payer` (payload du hub F10, codes `422`/`409`, exemple acompte → écritures) dans la doc technique du dépôt — vérification : les exemples documentés s'exécutent tels quels

## Workflow follow-up

- Fournir à Cécile les cas de tests F04 (créer une facture acompte → écriture générée ; marquer payée → statut MAJ + date_paiement ; numérotation sans trou ; double paiement → erreur ; calcul solde banque OK) avec données de test et résultat attendu ; elle teste avec 3 factures réelles (acompte, solde, carte cadeau) — critère de recette Phase 1 du cahier des charges.
- Recette signée par Cécile.
- `openspec archive change f04-module-factures-ecritures`.
- Commit `feat: F04 module factures + écritures (@F04)`.
