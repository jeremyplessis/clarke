# Tasks — F07 : Déploiement Activepieces + connexion MCP

## 1. Déploiement conteneurisé du hub

- [ ] 1.1 Écrire `hub/docker-compose.yml` (Activepieces version épinglée, volume persistant pour sa base interne, `restart: unless-stopped`) — vérification : `docker compose up -d` dans `hub/` démarre le service sans erreur
- [ ] 1.2 Brancher le hub derrière le reverse proxy HTTPS existant (F01) avec redirection HTTP→HTTPS — vérification : accès en HTTP redirigé, interface Activepieces servie en HTTPS
- [ ] 1.3 Créer le compte d'administration Activepieces et restreindre l'accès aux personnes non authentifiées — vérification : accès sans session → refusé

## 2. Secrets et configuration

- [ ] 2.1 Créer `hub/.env.example` listant toutes les variables attendues (clés API Fotostudio et WordPress, jeton JWT du cœur, secrets internes Activepieces) et ajouter `.env` au `.gitignore` — vérification : `git grep` ne trouve aucun secret en clair dans le dépôt
- [ ] 2.2 Provisionner le jeton JWT du hub pour l'API du cœur métier et le charger par variable d'environnement — vérification : un appel authentifié de test depuis le hub vers `GET /health` protégé du cœur aboutit

## 3. Connecteur MCP Fotostudio

- [ ] 3.1 Configurer le connecteur MCP Fotostudio dans Activepieces avec sa clé en variable d'environnement — vérification : le connecteur apparaît comme actif dans l'interface
- [ ] 3.2 Lancer un appel de test en lecture (liste des réservations) et tracer le résultat — vérification : le connecteur répond avec des données exploitables, aucune donnée Fotostudio modifiée
- [ ] 3.3 Tester le comportement avec un token invalide — vérification : erreur explicite d'authentification affichée, service hub toujours opérationnel

## 4. Connecteur MCP site WordPress

- [ ] 4.1 Configurer le connecteur MCP du site WordPress avec sa clé en variable d'environnement — vérification : le connecteur apparaît comme actif dans l'interface
- [ ] 4.2 Lancer un appel de test en lecture sur le site — vérification : le connecteur répond, aucun contenu publié ni modifié sur le site

## 5. Résilience et documentation

- [ ] 5.1 Tester le comportement du hub quand un service distant est injoignable (connecteur arrêté) — vérification : erreur tracée avec message compréhensible, pas de crash du hub
- [ ] 5.2 Rédiger la documentation de déploiement du hub (`docs/` : installation, variables d'environnement, plan de secours CSV/webhooks) — vérification : le déploiement est rejouable en suivant uniquement la documentation
- [ ] 5.3 Intégrer la base interne du hub aux sauvegardes existantes (F01) — vérification : une sauvegarde du volume hub apparaît avec la sauvegarde nocturne

## Workflow follow-up

- Fournir à Cécile les cas de tests F07 (Activepieces accessible en HTTPS, connecteur MCP Fotostudio répond, connecteur MCP WordPress répond, mauvais token → erreur propre) avec données de test et résultat attendu.
- Recette : Cécile ouvre l'interface Activepieces et voit les connecteurs actifs.
- Recette signée par Cécile.
- `openspec archive change f07-activepieces-mcp` après validation.
- Commit `feat: F07 déploiement Activepieces + connexion MCP (@F07)`.
