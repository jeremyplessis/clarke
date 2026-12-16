# Tasks — F15 : Flow F4, relance fidélisation « 1 an bébé »

## 1. Sélection des familles dans le cœur métier

- [ ] 1.1 Implémenter l'endpoint de sélection des clients « premier anniversaire du jour » (date_naissance = date du jour − 1 an exactement) — vérification : avec des clients de test (J−1 an, J−11 mois, J−13 mois, sans date), seul le client J−1 an est retourné
- [ ] 1.2 Écrire les tests de sélection (anniversaire exact retenu, sans date_naissance ignoré sans erreur, aucun résultat → liste vide) — vérification : `pytest tests/` passe
- [ ] 1.3 Écrire la migration du marqueur d'envoi (client + date anniversaire, unique) pour l'idempotence — vérification : deuxième enregistrement du même couple client/anniversaire rejeté

## 2. Prompt de l'agent IA

- [ ] 2.1 Rédiger `agent-ia/prompts/relance-1an.md` v1.0 selon le canevas de l'annexe A.5 (rôle, personnalisation prénom parent/bébé/civilité, offre tirage 3 mois, ton chaleureux et court, sortie objet + corps) — vérification : le prompt produit un mail contenant prénoms, civilité adaptée et l'offre de tirage sur un jeu de données de test
- [ ] 2.2 Gérer les données de personnalisation manquantes : formulation neutre si le sexe du bébé est inconnu, prénom obligatoire sinon la famille est écartée et signalée — vérification : test avec un client sans prénom de bébé → pas d'envoi, entrée de journal
- [ ] 2.3 Vérifier l'interchangeabilité : exécuter le prompt via deux fournisseurs configurés dans `agent-ia/config.yaml` (ex. Claude puis Mistral) — vérification : même format de sortie (objet + corps), consignes respectées dans les deux cas

## 3. Flow F4 dans Activepieces

- [ ] 3.1 Créer le flow `relance-1an` (cron quotidien 9h) : appel de l'endpoint de sélection, génération des mails par l'agent IA, envoi via le connecteur Fotostudio (secours Gmail), pose du marqueur après envoi accepté — vérification : exécution manuelle en recette avec 2 familles fictives → 2 mails reçus, marqueurs posés
- [ ] 3.2 Gérer les erreurs par famille : échec d'envoi d'un mail n'interrompt pas les autres, échec journalisé et signalé à Cécile — vérification : test avec une adresse invalide → les autres mails partent, l'échec est signalé
- [ ] 3.3 Gérer l'idempotence : rejouer le flow le même jour → aucun double envoi — vérification : deuxième exécution → 0 nouveau mail
- [ ] 3.4 Exporter le flow dans `hub/flows/` — vérification : l'export versionné reflète le flow déployé en recette

## 4. Tests d'ensemble et documentation

- [ ] 4.1 Rejouer les cas de tests F15 en recette : 2 familles fictives (sexe différent) → mails reçus avec prénom et civilité personnalisés ; offre tirage 3 mois présente ; famille sans date_naissance ignorée — vérification : les 4 cas passent
- [ ] 4.2 Documenter le flow F4, le prompt relance-1an.md et la procédure de désinscription/rollback dans la doc technique — vérification : un tiers comprend la chaîne sélection → IA → envoi et sait couper le flow

## Workflow follow-up
- Fournir à Cécile les cas de tests F15 (2 familles fictives avec date_naissance = −1 an ; mail reçu avec prénom et civilité personnalisés ; offre tirage dans les 3 mois présente ; famille sans date_naissance ignorée) avec données de test et résultat attendu.
- Recette signée par Cécile (critère CdC Phase 3 : 2 familles fictives, mails reçus personnalisés).
- `openspec archive change f15-flow-relance-1an` après validation.
- Commit `feat: F15 flow relance 1 an (@F15)`.
