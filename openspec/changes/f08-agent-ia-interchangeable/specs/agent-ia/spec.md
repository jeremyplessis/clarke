# Spec Delta — `agent-ia`

## Purpose
L'agent IA est la brique qui rédige les brouillons de réponse, relances et récaps utilisés par les flows d'automatisation. Ce change rend l'agent interchangeable : le fournisseur (Claude, Mistral ou autre) se choisit par configuration uniquement, et les prompts sont versionnés dans le dépôt, indépendants du fournisseur.

## ADDED Requirements

### Requirement: Appel au fournisseur IA via couche d'abstraction
Le système SHALL exposer une couche d'abstraction d'appel aux modèles IA (API compatible OpenAI) permettant d'envoyer un prompt et de recevoir une réponse textuelle. Les clés d'API des fournisseurs MUST être stockées en variables d'environnement.

#### Scenario: Appel avec le fournisseur primaire
- **WHEN** un appel IA est effectué avec la configuration pointant vers le fournisseur primaire (par exemple Claude)
- **THEN** une réponse est reçue dans le délai attendu et le texte exploitable est retourné à l'appelant

#### Scenario: Aucune clé en clair dans le dépôt
- **WHEN** le dépôt est inspecté après configuration de la couche
- **THEN** aucune clé d'API n'est présente en clair ; seules les variables d'environnement documentées la référencent

### Requirement: Interchangeabilité par configuration
Le changement de fournisseur IA MUST être réalisable en modifiant uniquement le fichier de configuration (`agent-ia/config.yaml`), sans aucune modification de code ni de prompt. La configuration MUST être relue après modification pour être appliquée.

#### Scenario: Changement de fournisseur
- **WHEN** le fichier de configuration est modifié pour pointer vers un autre fournisseur (par exemple de Claude vers Mistral)
- **AND** un appel IA est relancé
- **THEN** l'appel aboutit auprès du nouveau fournisseur sans qu'aucun code ni aucun prompt n'ait été modifié

#### Scenario: Structure de configuration stable
- **WHEN** la configuration est lue au démarrage ou rechargée
- **THEN** les paramètres attendus (fournisseur, modèle, paramètres d'appel) sont validés et une configuration incomplète produit une erreur explicite

### Requirement: Prompts versionnés et indépendants du fournisseur
Les prompts MUST être versionnés dans le dépôt (`agent-ia/prompts/`), utiliser un format de templating des données métier (client, demande, KPI…) et produire un format de sortie identique quel que soit le fournisseur.

#### Scenario: Même prompt, deux fournisseurs
- **WHEN** le même prompt est exécuté successivement avec deux fournisseurs différents
- **THEN** les deux réponses respectent le format de sortie attendu par le prompt (par exemple « texte du mail prêt à copier-coller »)

#### Scenario: Templating des données métier
- **WHEN** un prompt est exécuté avec des données métier (nom du client, canal, type de séance)
- **THEN** la réponse produite intègre ces données aux emplacements prévus par le prompt

### Requirement: Erreurs et indisponibilité maîtrisées
Lorsque le fournisseur IA est indisponible ou en erreur, la couche d'abstraction MUST renvoyer une erreur explicite à l'appelant, ou basculer sur un fournisseur de secours si configuré, sans perdre la requête d'origine ni interrompre le service appelant.

#### Scenario: Fournisseur indisponible avec fallback
- **WHEN** le fournisseur primaire est indisponible et qu'un fournisseur de secours est configuré
- **THEN** l'appel est rejoué auprès du fournisseur de secours et la réponse retournée, l'événement étant tracé

#### Scenario: Fournisseur indisponible sans fallback
- **WHEN** le fournisseur est indisponible et qu'aucun fournisseur de secours n'est configuré
- **THEN** une erreur explicite est renvoyée à l'appelant avec la cause, sans crash du service appelant
