# Tasks — F10 : Flow F2 — facture Fotostudio → compta automatique

## 1. Flow et déclencheur

- [ ] 1.1 Créer le flow Activepieces `facture-to-compta` déclenché par le webhook Fotostudio « paiement reçu », et documenter le contrat du payload (client, séance éventuelle, numéro, type, montants, moyen de paiement, `fotostudio_id`) — vérification : un paiement simulé déclenche le flow (visible dans l'historique d'exécution)
- [ ] 1.2 Implémenter la vérification d'existence par `fotostudio_id` (facture déjà payée → ignorer et tracer ; existante non payée → aller au marquage ; absente → créer) — vérification : trois exécutions de test couvrent les trois branches

## 2. Création de facture et marquage payée

- [ ] 2.1 Implémenter la création de facture dans clarke (`POST /factures`, statut initial `emise`, type `acompte|solde|produit|carte_cadeau`, montants HT/TVA/TTC) — vérification : la facture apparaît dans l'écran `/factures` avec son identifiant Fotostudio
- [ ] 2.2 Implémenter le marquage payée (`PATCH /factures/{id}/payer` avec date et moyen de paiement) — vérification : statut `payee`, `date_paiement` et `moyen_paiement` renseignés
- [ ] 2.3 Vérifier que les écritures générées automatiquement par clarke (débit 512 / crédit 7xx) et la mise à jour des KPI (F04/F06) résultent du marquage payée — vérification : les écritures existent et le KPI de la période reflète le paiement, sans code nouveau côté clarke

## 3. Idempotence et cohérence

- [ ] 3.1 Tester le paiement en double (rejeu du même webhook) — vérification : aucune facture ni écriture en double, traitement silencieux, incident tracé
- [ ] 3.2 Tester le cas « facture existante non payée » — vérification : pas de doublon, marquage payée unique, écritures générées une seule fois
- [ ] 3.3 Vérifier le solde du compte banque après plusieurs paiements — vérification : le solde calculé depuis les écritures correspond à la somme des paiements traités

## 4. Cas d'erreur

- [ ] 4.1 Implémenter la branche « payload incomplet » — vérification : aucune écriture incohérente créée, incident tracé et signalé à Cécile
- [ ] 4.2 Implémenter le traçage des échecs d'étape (API clarke indisponible, client introuvable) et la possibilité de rejeu — vérification : erreur tracée avec l'étape en cause, paiements suivants traités, rejeu du paiement aboutit

## 5. Recette de bout en bout et documentation

- [ ] 5.1 Exporter et versionner le flow dans `hub/flows/` — vérification : le flow est importable depuis le dépôt sur un hub vierge
- [ ] 5.2 Réaliser le test complet du calendrier : 3 paiements Fotostudio simulés (acompte, solde, produit) — vérification : écritures générées dans clarke, KPI mis à jour, doublon ignoré sans erreur
- [ ] 5.3 Rédiger la documentation du flow (`docs/` : déroulé, rattrapage via MCP en cas de webhook perdu, procédure de rejeu) — vérification : un rattrapage est exécutable en suivant uniquement la documentation

## Workflow follow-up

- Fournir à Cécile les cas de tests F10 (3 paiements Fotostudio simulés — acompte, solde, produit ; écritures générées dans clarke ; KPI mis à jour ; paiement en double ignoré sans erreur) avec données de test et résultat attendu.
- Recette : Cécile vérifie que sa compta se met à jour toute seule.
- Recette signée par Cécile.
- `openspec archive change f10-flow-facture-compta` après validation.
- Commit `feat: F10 flow facture Fotostudio → compta (@F10)`.
