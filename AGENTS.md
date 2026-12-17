# AGENTS.md — Projet Cécile Plessis Photographe

## Objectif du projet

Réaliser l'étude technique du projet de refonte complète du système d'information de l'entreprise **Cécile Plessis Photographe** et aboutir à un **cahier des charges** permettant sa réalisation.

L'**outil à réaliser** dans ce projet s'appelle **clarke** (le cœur métier sur mesure : compta, charges, KPI, demandes). Ne plus désigner cet outil par « cœur » ou « cœur métier » dans les documents — ces termes restent réservés aux emplois génériques (« cœur du système », « cœur du métier » au sens photographique). Voir l'entrée `#clarke` du glossaire.

## Suivi des changements

Le suivi des changements est fait dans le fichier `CHANGELOG.md` :

- **Une entrée maximum par jour** : les entrées sont intitulées par **date de création décroissante** (la plus récente en premier), au format : `Le 12/12/2026`.
- **Toujours relire `CHANGELOG.md` juste avant d'écrire dedans** : le fichier peut être modifié par d'autres outils entre deux de nos modifications (ne jamais repartir d'une version en cache ou en mémoire).
- Chaque entrée commence par un **résumé de la journée (20 lignes maximum)**.
- **Tous les détails** des changements du jour (avec leur horodatage précis) sont ensuite **masqués dans un repli** (`<details>` en markdown et en HTML).

## Présentation des documents HTML

- La **zone d'affichage** occupe **au minimum 85 % de la largeur** de la fenêtre.
- Le **corps de texte** est en **17 px** (taille de police racine), légèrement plus grande que la valeur par défaut.

## Gestion du dépôt git

- À **chaque étape importante du projet**, le dépôt git est géré en réalisant **le commit associé** à l'étape.
- Les messages de commit suivent le format **conventional commits** (`docs:`, `feat:`, `fix:`, etc.).

## Hébergement

Un **serveur dédié à domicile** peut être hébergé si besoin — une machine **distincte du poste de travail de Cécile**, probablement **sous Linux**. C'est une option d'hébergement à considérer pour la solution : elle évite les coûts de location (VPS), au prix d'une maintenance et de sauvegardes à assumer localement (disponibilité, sécurité, accès distant).

## Écosystème matériel

Tout l'écosystème matériel de travail de Cécile est **Apple** :

- **iPhone 16 Pro** — appareil nomade (mails, réseaux sociaux, photos, prises de vue) ;
- **Mac Studio M2** — poste de travail principal de Cécile (machine **cliente**).

La solution retenue doit être **parfaitement compatible Apple** (macOS / iOS) : interface utilisable sur iPhone, aucune dépendance à Windows. Le service, lui, sera rendu via un **serveur** distinct (voir la section « Hébergement »).

## Intégrations existantes

- Le **site WordPress** (cecileplessis.com) est **hébergé chez OVH sur un serveur mutualisé** et sa mise en page est assurée par **Thrive Architect** (extension WordPress de construction de pages visuelle).
- **Fotostudio** et le **site WordPress** disposent de **connecteurs MCP**, utilisables pour automatiser des tâches.
- **Gmail** est utilisé par Fotostudio pour envoyer les messages mis en forme par ses soins ; lorsqu'un message client arrive sur Gmail, il est **automatiquement repris dans Fotostudio** et **rattaché au dossier** du prospect / client.
- **Google My Business** est utilisé pour la fiche établissement : visibilité sur Google Maps et la recherche locale, gestion des avis clients.

## Tâches planifiées

La solution doit permettre de **confier des tâches planifiées au système** : envois de mails, relances, établissement d'un planning de travail à destination de Cécile, etc.

## Documentation

- Tous les fichiers de documentation, **y compris `CHANGELOG.md`**, sont écrits en **markdown**, **à l'exception du présent fichier AGENTS.md**.
- Chaque fichier markdown est **doublé d'une version HTML** respectant la charte graphique décrite dans le fichier `Charte Graphique Cécile Plessis.pdf`.

## Gestion des branches et workflow git

Cette section décrit le workflow complet d'une demande de développement et celui d'une publication de version. Si une skill externe décrit un workflow équivalent (p. ex. `traiter-demande` ou `publier-version`), **les règles du présent fichier priment** : versions au format `AAAAMMJJTHHMM`, branches `main`/`develop`, exécution directe des commandes git par l'agent.

### Workflow d'une demande de développement

1. **Arbre de travail propre** avant de commencer : `git status --short` ne doit rien afficher. Sinon, signaler les fichiers en attente avant d'aller plus loin (ils seraient emportés sur la branche de travail).
2. **Branche dédiée** au format `feat/FXX-nom`, `fix/…` ou `docs/…`, **créée depuis `develop`** (à jour de sa version distante : `git fetch origin` puis fusion de `origin/develop`). Jamais de travail directement sur `main` ni `develop`. En cas de conflit à la fusion, **s'arrêter**, lister les fichiers en conflit et proposer une résolution.
3. **Spécification OpenSpec d'abord** : construire le change avec la skill `openspec-propose` (proposal, design, specs, tasks) sous `openspec/changes/<nom>/`, puis le committer (message de type `docs`). Toute demande d'ajustement ultérieure passe par `openspec-update-change`, suivie d'un nouveau commit `docs`.
4. **Implémentation** du change avec la skill `openspec-apply-change`, puis **tests** : suites automatisées du projet + **recette validée par Cécile**. En cas d'échec d'un test ou de bug signalé : corriger, puis relancer les tests concernés, **sans repasser par la spécification** ; ne revenir à l'étape de spécification que si Cécile le demande explicitement.
5. **Finalisation** :
   - la **documentation** reflète tout ajout ou modification (option, commande, comportement) ;
   - **commit d'implémentation** au format conventional commits (`feat:`/`fix:`), avec le suffixe `@FXX` quand le travail relève d'un change OpenSpec ;
   - **archivage du change** (`openspec-archive-change`), puis contrôle : `openspec validate --specs --strict` (en cas d'erreur, **s'arrêter** et le signaler) ;
   - **mise à jour du `CHANGELOG.md`** (voir « Suivi des changements ») + commit.
6. **Push de la branche**, **merge sur `develop`** + push, puis **suppression de la branche**.

### Publication d'une version

1. **Numéro de version** : `AAAAMMJJTHHMM` (ex. : `20261215T0026`), strictement postérieur au dernier tag (`git tag --sort=-v:refname | head -1`) et inexistant en local comme à distance (`git tag -l` et `git ls-remote --tags origin` vides).
2. **Contrôles préalables** : arbre de travail propre (`git status --short` vide) ; balises du `CHANGELOG.md` équilibrées (`<details>` et `</details>` en nombre égal). En cas de contrôle non satisfait, **s'arrêter** et signaler le contrôle en cause.
3. **Mise en version du CHANGELOG** : regroupement des entrées CHANGELOG du jour sous une entrée titrée `vAAAAMMJJTHHMM`, puis **commit sur `develop`**.
4. **Merge `develop` → `main`** + push.
5. **Tag annoté `vAAAAMMJJTHHMM`** sur `main`, avec un message récapitulatif, puis push du tag. Vérifier ensuite que le tag désigne bien le commit de `origin/main` (`git ls-remote --tags origin` vs `git rev-parse origin/main`).
6. **Nettoyage** : retour sur `develop` (à jour, `git pull origin develop`), suppression des branches de mise en version temporaires éventuelles.

### Règles de sécurité git

- **Jamais de `git branch -D`** (suppression forcée) : si `git branch -d` refuse (merge squash/rebase), le signaler et laisser la décision.
- **Jamais de force push**, **jamais de suppression ou de déplacement d'un tag** déjà publié.
- En cas d'échec à une étape (conflit, commande en erreur, contrôle non satisfait) : **s'arrêter, signaler et proposer une action corrective** — ne pas improviser.
- **Reprise après interruption de session** : déduire l'étape atteinte de l'état du dépôt (branche courante, `git status --short`, commits de la branche `git log --oneline origin/develop..HEAD`, change OpenSpec actif ou archivé sous `openspec/changes/`, haut du `CHANGELOG.md` sur `develop` et `main`), puis la faire confirmer avant de reprendre.

## Style de rédaction des documents

Tous les documents de documentation suivent les règles suivantes :

- **Ton léger** : rédaction détendue, utilisation d'**émoticônes**.
- **Lisibilité** : privilégier **schémas et graphiques** (diagrammes Mermaid en markdown, équivalents visuels en HTML) aux longs pavés de texte.
- **Orientation utilisateur·ice** : les documents sont écrits pour la personne qui utilise l'outil au quotidien (Cécile) ; expliquer ce que chaque chose change concrètement pour elle.
- **Parties techniques masquées** : les détails techniques sont placés dans des **replis** (blocs `<details>` en markdown et en HTML), visibles uniquement par qui les ouvre.
- **Glossaire** : chaque terme un peu trop technique (SaaS, API, CRM, KPI…) est défini dans le glossaire partagé (`documentation/glossaire.md` + version HTML), auquel chaque document renvoie. Sa **première occurrence dans chaque document** est liée par un lien hypertexte vers l'entrée correspondante du glossaire (ancres `#terme`).

## Équipe de réalisation

La réalisation est **majoritairement confiée à un agent IA Claude Pro** (ou un abonnement supérieur si nécessaire), **guidé par Cécile** (orientations, validation) et **aidé par Jérémy** (revue, appui technique).

## Agent IA interchangeable

L'agent IA chargé de l'automatisation dans la solution retenue doit être **interchangeable** : aucune dépendance à un agent plutôt qu'un autre (Claude, ChatGPT, Gemini, Mistral, modèle local…). Il est branché derrière une interface standard, ses prompts et outils sont documentés et versionnés indépendamment du fournisseur, et changer d'agent ne doit nécessiter qu'un changement de configuration.

## Outils open source et gratuits

La solution retenue doit utiliser **au maximum des outils open source et gratuits** : chaque composant logiciel (hub d'automatisation, base de données, serveur, bibliothèques, etc.) est choisi en priorité parmi les solutions libres, auto-hébergeables et sans coût de licence. Un outil payant n'est envisagé qu'en dernier recours, lorsqu'aucun équivalent open source satisfaisant n'existe, et ce choix doit être justifié explicitement dans l'étude technique.

## Règles pour l'étude des solutions

Pour chaque solution étudiée, le document d'analyse doit indiquer :

- les **points forts** et les **points faibles** de la solution ;
- une **estimation de la durée de réalisation** (équipe : agent IA Claude Pro guidé par Cécile et aidé par Jérémy) ;
- une **estimation du coût de réalisation** ;
- une **estimation du coût annuel** de la solution en exploitation.

Les estimations présentent explicitement leurs hypothèses (rythme de travail, prix des abonnements) et une marge d'incertitude.

## Versionnage et contenu du cahier des charges

Le document contenant le **cahier des charges** du projet de refonte porte en son sein un **numéro de version de type timestamp** au format `AAAAMMJJTHHMM` (ex. : `20261212T0830`), afin d'être facilement identifiable.

Le cahier des charges doit également **détailler un planning de réalisation**, afin que l'utilisateur·ice ait une **vision globale du projet et de son avancement**.
