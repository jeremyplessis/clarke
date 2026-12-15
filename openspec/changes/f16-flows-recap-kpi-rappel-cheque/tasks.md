# Tasks — F16 : Flows F6 + F7, récap KPI hebdo et rappel chèque

## 1. Cœur métier : chèques non déposés

- [ ] 1.1 Écrire la migration ajoutant la date de dépôt en banque sur les factures (absente = non déposé) — vérification : migration appliquée en dev, valeur absente bien interprétée comme « non déposé »
- [ ] 1.2 Implémenter la sélection des chèques en retard : factures payées par `cheque`, paiement enregistré depuis plus de 7 jours, non déposées — vérification : jeu de test (chèque J−8, chèque J−2, virement J−15, chèque déposé J−10) → seul le chèque J−8 est retourné
- [ ] 1.3 Implémenter le marquage « déposé » d'un chèque depuis l'API et l'écran des factures — vérification : chèque marqué déposé → absent de la sélection suivante
- [ ] 1.4 Écrire les tests de sélection et de marquage — vérification : `pytest tests/` passe

## 2. Flow F7 : rappel chèque

- [ ] 2.1 Créer le flow `rappel-cheque` (cron quotidien 10h) : appel de la sélection du cœur → notification appli (zone alertes du tableau de bord) + mail détaillé (facture, montant, date d'encaissement, ancienneté) — vérification : avec un chèque fictif à J−8, alerte appli + mail reçus avec les bonnes informations
- [ ] 2.2 Gérer les cas limites : aucun chèque en retard (exécution silencieuse), plusieurs chèques (tous listés) — vérification : test avec 3 chèques en retard → les 3 figurent dans l'alerte
- [ ] 2.3 Vérifier la cessation : chèque marqué déposé → plus aucune alerte au cron suivant ; non déposé → rappel renvoyé le lendemain — vérification : deux exécutions consécutives avant/après marquage
- [ ] 2.4 Exporter le flow dans `hub/flows/` — vérification : l'export versionné reflète le flow déployé en recette

## 3. Prompt et flow F6 : récap KPI hebdo

- [ ] 3.1 Rédiger `agent-ia/prompts/recap-kpi.md` v1.0 selon le canevas de l'annexe A.5 (données kpi, consigne d'alerte prioritaire si baisse > 20 %, 1 action concrète, sortie mail 3 sections max) — vérification : sur un jeu de données de test, le mail généré respecte les 3 sections et cite les bons chiffres
- [ ] 3.2 Implémenter la comparaison du cumul à date du mois en cours vs même stade du mois précédent, avec détection déterministe de la baisse > 20 % côté flow — vérification : données de test en baisse de 25 % → alerte prioritaire ; baisse de 10 % → pas d'alerte
- [ ] 3.3 Créer le flow `recap-kpi-hebdo` (cron lundi 8h) : lecture de `GET /kpi/dashboard` du mois en cours → agent IA → mail à Cécile — vérification : déclenchement manuel en recette → mail reçu avec CA, demandes et taux de conversion du mois
- [ ] 3.4 Gérer la période sans données (mail explicite « pas de données ce mois-ci », sans erreur) et l'indisponibilité de l'agent IA (nouvelle tentative dans la matinée, signalement appli à défaut) — vérification : test avec dashboard vide → mail propre reçu ; test avec IA coupée → notification appli d'incident
- [ ] 3.5 Vérifier l'interchangeabilité du fournisseur IA sur le prompt recap-kpi.md (deux fournisseurs via `config.yaml`) — vérification : même format de sortie, mêmes consignes respectées
- [ ] 3.6 Exporter le flow dans `hub/flows/` — vérification : l'export versionné reflète le flow déployé en recette

## 4. Tests d'ensemble et documentation

- [ ] 4.1 Rejouer les cas de tests F16 en recette : lundi 8h → récap reçu avec les chiffres du mois ; alerte CA en baisse > 20 % → prioritaire ; chèque J−8 → alerte reçue ; chèque J−2 → pas d'alerte — vérification : les 4 cas passent
- [ ] 4.2 Documenter les flows F6 et F7, le champ de dépôt de chèque et le prompt recap-kpi.md dans la doc technique — vérification : un tiers comprend la chaîne de chaque flow et sait couper l'un ou l'autre

## Workflow follow-up
- Fournir à Cécile les cas de tests F16 (récap du lundi avec chiffres du mois ; alerte prioritaire si CA en baisse > 20 % ; chèque déposé il y a 8 jours → alerte ; chèque déposé il y a 2 jours → pas d'alerte) avec données de test et résultat attendu.
- Recette signée par Cécile (critère : récap du lundi reçu et format validé).
- `openspec archive change f16-flows-recap-kpi-rappel-cheque` après validation.
- Commit `feat: F16 flows récap KPI hebdo + rappel chèque (@F16)`.
