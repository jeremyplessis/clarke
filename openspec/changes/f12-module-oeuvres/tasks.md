# Tasks — F12 : Module œuvres (photographie artistique)

## 1. CRUD œuvres et API

- [ ] 1.1 Implémenter les routes `/oeuvres` (créer, lister, consulter, modifier, supprimer) sur la table `oeuvres` du schéma A.1, avec validation des champs (titre, prix HT, technique `tirage|toile|numerique`, statut `disponible|reservee|vendue`) — vérification : création puis modification puis consultation d'une œuvre fictive via l'API
- [ ] 1.2 Refuser la suppression d'une œuvre au statut « vendue » — vérification : requête de suppression → erreur explicite, œuvre toujours présente
- [ ] 1.3 Écrire les tests automatisés du CRUD (création, modification, suppression refusée si vendue) — vérification : `pytest tests/` passe

## 2. Vente d'œuvre et facture automatique

- [ ] 2.1 Implémenter l'opération « marquer vendue » (œuvre `disponible` ou `reservee` + client acheteur existant + moyen de paiement) — vérification : l'œuvre passe à « vendue » avec son acheteur renseigné
- [ ] 2.2 Générer automatiquement la facture de type « oeuvre » via le service factures de F04 (numérotation `FAAAA-NNN` séquentielle, prix HT de l'œuvre, acheteur) — vérification : la facture apparaît dans `/factures` avec le type « oeuvre » et la numérotation sans trou
- [ ] 2.3 Refuser la vente sans acheteur et la revente d'une œuvre déjà vendue — vérification : erreur explicite dans les deux cas, aucune facture en double créée
- [ ] 2.4 Vérifier que le paiement de la facture d'œuvre génère les écritures compta artiste et alimente URSSAF/KPI (mécanisme F04/F05/F06) — vérification : facture d'œuvre marquée payée → écritures débit 512 / crédit 7xx présentes, KPI du mois reflète la vente

## 3. Écran `/oeuvres`

- [ ] 3.1 Créer l'écran `/oeuvres` (liste des œuvres avec statut, filtre par statut, bouton « ajouter œuvre », actions changer statut / marquer vendue) — vérification : une œuvre créée via l'écran est visible dans la liste
- [ ] 3.2 Implémenter l'export de la liste des œuvres (attributs + statut) — vérification : le fichier exporté s'ouvre et contient les œuvres attendues
- [ ] 3.3 Vérifier le responsive Mac + iPhone de l'écran — vérification : l'écran reste lisible et utilisable sur un écran étroit

## 4. Recette et documentation

- [ ] 4.1 Réaliser la recette de vente fictive de bout en bout — vérification : créer une œuvre → la marquer vendue → facture « oeuvre » générée → la payer → écritures compta visibles
- [ ] 4.2 Rédiger la documentation du module (`docs/` : gestion du catalogue, procédure de vente, convention clarke/Fotostudio pour les ventes artiste) — vérification : une vente est réalisable en suivant uniquement la documentation

## Workflow follow-up

- Fournir à Cécile les cas de tests F12 (créer une œuvre → visible ; la marquer vendue → facture auto générée ; compta artiste mise à jour ; export de la liste des œuvres) avec données de test et résultat attendu.
- Recette : Cécile enregistre une vente d'œuvre fictive et retrouve la vente dans sa compta.
- Recette signée par Cécile.
- `openspec archive change f12-module-oeuvres` après validation.
- Commit `feat: F12 module œuvres (@F12)`.
