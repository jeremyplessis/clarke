# Tasks — F08 : Agent IA interchangeable (couche d'abstraction)

## 1. Couche d'abstraction

- [ ] 1.1 Créer `agent-ia/` conforme à l'arborescence A.6 (`prompts/`, `tools/`, `config.yaml`) et intégrer une bibliothèque d'abstraction type LiteLLM (version épinglée) — vérification : un script d'appel de test s'exécute et retourne une réponse
- [ ] 1.2 Implémenter le chargement et la validation de `agent-ia/config.yaml` (fournisseur, modèle, paramètres, fournisseur de secours) avec relecture à chaque appel — vérification : modifier la config puis relancer un appel applique le nouveau fournisseur sans redémarrage
- [ ] 1.3 Stocker les clés d'API en variables d'environnement, documentées dans `.env.example` — vérification : `git grep` ne trouve aucune clé en clair dans le dépôt

## 2. Prompts versionnés

- [ ] 2.1 Définir le format de prompt de l'annexe A.5 (frontmatter + placeholders `{{…}}`) et le mécanisme de templating des données métier — vérification : un prompt d'essai avec données fictives produit un texte intégrant ces données
- [ ] 2.2 Créer les amorces de prompts `agent-ia/prompts/demande-reponse.md` et `agent-ia/prompts/recap-kpi.md` au format A.5 (finalisées par F09/F16) — vérification : les deux prompts se chargent et s'exécutent

## 3. Tests d'interchangeabilité

- [ ] 3.1 Tester l'appel avec le fournisseur primaire (par exemple Claude) — vérification : réponse reçue, texte exploitable retourné
- [ ] 3.2 Changer `config.yaml` pour un second fournisseur (par exemple Mistral) et rejouer le même prompt — vérification : réponse reçue du second fournisseur, aucun code ni prompt modifié
- [ ] 3.3 Comparer les sorties des deux fournisseurs sur le même prompt — vérification : les deux réponses respectent le format de sortie déclaré par le prompt
- [ ] 3.4 Écrire les tests automatisés de la couche (appel mocké, rechargement de config, templating) — vérification : `pytest tests/` passe

## 4. Erreurs, fallback et branchement hub

- [ ] 4.1 Implémenter le fallback vers le fournisseur de secours avec traçage de l'événement — vérification : fournisseur primaire injoignable (clé invalide simulée) → réponse obtenue via le secours, événement tracé
- [ ] 4.2 Implémenter l'erreur explicite quand aucun secours n'est configuré — vérification : message d'erreur compréhensible retourné à l'appelant, service appelant non interrompu
- [ ] 4.3 Brancher un appel de test depuis Activepieces vers la couche (petit flow « ping IA ») — vérification : le flow hub reçoit la réponse de la couche agent-ia

## 5. Documentation

- [ ] 5.1 Rédiger la documentation de la couche (`docs/` : format de prompt A.5, variables d'environnement, procédure de changement de fournisseur) — vérification : le changement Claude → Mistral est rejouable en suivant uniquement la documentation

## Workflow follow-up

- Fournir à Cécile les cas de tests F08 (appel IA avec Claude → réponse OK ; changement config.yaml vers Mistral → réponse OK ; même prompt, même format de sortie ; fournisseur indisponible → fallback ou erreur propre).
- Recette : critère Phase 2 du cahier des charges — le changement de fournisseur se fait par configuration uniquement, validé par Cécile avec deux fournisseurs.
- Recette signée par Cécile.
- `openspec archive change f08-agent-ia-interchangeable` après validation.
- Commit `feat: F08 agent IA interchangeable (@F08)`.
