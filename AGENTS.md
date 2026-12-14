# AGENTS.md — Projet Cécile Plessis Photographe

## Objectif du projet

Réaliser l'étude technique du projet de refonte complète du système d'information de l'entreprise **Cécile Plessis Photographe** et aboutir à un **cahier des charges** permettant sa réalisation.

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

### Règles d'implémentation

1. **Création d'une branche dédiée nommée** (`feat/FXX-nom`, `fix/…`, `docs/…`) **depuis `develop`**.
2. **Travail dans la branche** dédiée (jamais directement sur `main` ni `develop`).
3. Une fois le travail **testé** (tests unitaires OK + recette validée par Cécile) : commit + push.
4. **Merge sur `develop`** + push + **suppression de la branche**.

### Règles de publication d'une version

1. **Numéro de version** : `AAAAMMJJTHHMM` (ex. : `20261215T0026`).
2. **Regroupement des entrées CHANGELOG** du jour sous une entrée titrée `vAAAAMMJJTHHMM`.
3. **Commit sur `develop`**.
4. **Merge `develop` → `main`** + push.
5. **Tag annoté `vAAAAMMJJTHHMM`** sur `main`, avec un message récapitulatif.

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
