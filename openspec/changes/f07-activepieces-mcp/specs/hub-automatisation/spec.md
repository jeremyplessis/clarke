# Spec Delta — `hub-automatisation`

## Purpose
Le hub d'automatisation est la brique qui relie le site WordPress, Fotostudio, le cœur métier et l'agent IA. Ce change déploie Activepieces auto-hébergé en Docker sur le serveur du projet, l'expose en HTTPS authentifié, et connecte les connecteurs MCP de Fotostudio et du site, avec des secrets exclusivement en variables d'environnement.

## ADDED Requirements

### Requirement: Accessibilité HTTPS authentifiée
Le hub Activepieces auto-hébergé SHALL être servi en HTTPS et exiger une authentification pour accéder à son interface d'administration. Un accès non authentifié MUST être refusé.

#### Scenario: Accès à l'interface
- **WHEN** Cécile ouvre l'URL publique du hub depuis son navigateur (Mac ou iPhone) après s'être authentifiée
- **THEN** l'interface Activepieces se charge en HTTPS et affiche l'espace de travail

#### Scenario: Accès non authentifié
- **WHEN** une requête atteint l'interface du hub sans authentification
- **THEN** l'accès est refusé et aucune donnée de configuration n'est exposée

### Requirement: Connecteur MCP Fotostudio opérationnel
Le hub SHALL disposer d'un connecteur MCP Fotostudio configuré permettant d'interroger les données de réservations, contrats et factures. Le connecteur MUST répondre à un appel de test.

#### Scenario: Test du connecteur Fotostudio
- **WHEN** un appel de test est lancé depuis le hub vers le connecteur MCP Fotostudio
- **THEN** le connecteur répond avec des données Fotostudio exploitables (par exemple la liste des réservations accessibles)

#### Scenario: Données Fotostudio inchangées
- **WHEN** le connecteur Fotostudio est utilisé en lecture pour un test
- **THEN** aucune donnée de Fotostudio n'est modifiée ni supprimée

### Requirement: Connecteur MCP site WordPress opérationnel
Le hub SHALL disposer d'un connecteur MCP site WordPress configuré permettant d'envoyer et de lire des contenus du site. Le connecteur MUST répondre à un appel de test.

#### Scenario: Test du connecteur WordPress
- **WHEN** un appel de test est lancé depuis le hub vers le connecteur MCP du site WordPress
- **THEN** le connecteur répond et le site reste inchangé (aucune publication effectée par le test)

### Requirement: Secrets en variables d'environnement
Tous les secrets du hub (clés d'API des connecteurs, jeton JWT d'appel au cœur métier, identifiants) MUST être stockés en variables d'environnement et ne MUST jamais figurer en clair dans le dépôt git.

#### Scenario: Aucun secret dans le dépôt
- **WHEN** le dépôt est inspecté après configuration du hub
- **THEN** aucun secret n'est présent en clair ; seul un fichier d'exemple documente les variables attendues

#### Scenario: Jeton JWT du cœur disponible
- **WHEN** le hub est démarré avec sa configuration complète
- **THEN** il peut s'authentifier auprès de l'API du cœur métier grâce au jeton fourni par variable d'environnement

### Requirement: Erreurs de connexion traitées proprement
Lorsqu'une authentification ou une connexion à un connecteur échoue (mauvais token, service indisponible), le hub MUST renvoyer une erreur explicite et tracer l'échec, sans s'interrompre ni corrompre sa configuration.

#### Scenario: Mauvais token connecteur
- **WHEN** un appel est effectué vers un connecteur avec un token invalide
- **THEN** le hub affiche une erreur explicite indiquant la cause (authentification refusée) et l'exécution des autres flows n'est pas affectée

#### Scenario: Service distant indisponible
- **WHEN** un connecteur est appelé alors que le service distant est injoignable
- **THEN** l'erreur est tracée dans le hub avec un message compréhensible, sans crash du service hub
