# CHANGELOG — Projet de refonte du SI de Cécile Plessis Photographe

## v20261218T0911 — Le 18/12/2026

👥 **F02 (module clients) livré et validé par Cécile.** Clarke gère désormais les fiches clients : création, recherche, filtres, modification et effacement conforme au RGPD, sur ordinateur comme sur petit écran.

- 📇 **Fiches clients** : nom, prénom, coordonnées, type (particulier, galerie, collectivité…), provenance, date de naissance et notes ; contrôle des champs avec messages en français (e-mail invalide, nom obligatoire).
- 🔎 **Recherche et filtres** : recherche par nom ou prénom sans tenir compte des majuscules, filtres par type et par provenance, pagination par 25.
- 🗂️ **Fiche détaillée** avec l'historique du client (demandes, séances, factures), prêt pour les modules suivants.
- 🗑️ **Effacement RGPD** : confirmation obligatoire ; les données comptables (factures, écritures) sont conservées et rattachées à un client anonyme « Client effacé (RGPD) ».
- 🔌 **API `/api/v1/clients`** protégée par jeton (liste, création, détail, modification, suppression) documentée dans `documentation/technique/api.md`.
- 📱 **Affichage en cartes** sur écran étroit (iPhone) ; section « 👥 Tes clients » ajoutée au manuel utilisateur.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 09:08 · Recette F02 validée par Cécile

- 7 tests métiers passés : création de 5 clients fictifs, recherche (« gar », « GAR », « zzz »), filtres type/provenance, modification d'une fiche, e-mail invalide à la création et à la modification, effacement avec annulation puis confirmation, affichage en cartes sur fenêtre étroite.
- Implémentation réalisée la veille sur `feat/F02-module-clients` (commit `51ee44b`) : migration `0001_index_clients.sql`, `app/schemas.py`, `app/services/client_service.py`, `app/routes/clients.py`, gabarits `app/templates/clients/`, 21 tests ajoutés (46 au total, au vert).

### 09:10 · Archivage du change F02

- `openspec archive` → `openspec/changes/archive/2026-12-18-f02-module-clients`, spec `openspec/specs/clients` créée ; `openspec validate --specs --strict` OK (2 specs).

</details>

## v20261217T1631 — Le 17/12/2026

🚀 **Début de la construction de clarke : F01 (socle technique + base de données sécurisée) livré et validé par Cécile.** Clarke tourne sur le Mac de Cécile en attendant le serveur, avec sa base de données, sa connexion par mot de passe et ses sauvegardes automatiques.

- 🗄️ **Base de données de référence** : les 8 tables du cahier des charges (clients, demandes, séances, factures, écritures, comptes, œuvres, KPI) avec leurs contraintes, plus un mécanisme de migrations versionnées.
- 🔐 **Connexion sécurisée** : mot de passe choisi par Cécile à la première visite (hash bcrypt), jeton JWT pour l'API, `GET /health` libre ; HTTPS obligatoire en production.
- 💾 **Sauvegardes** : copie horodatée chaque nuit (serveur) ou au démarrage si > 24 h (Mac), rotation 30 jours + une copie par mois, copie externe rclone, restauration testée.
- 🍎 **Lanceur macOS `Clarke.command`** repris de l'outil KPI (mise à jour automatique, navigateur ouvert tout seul) ; code de l'outil KPI copié dans `reprise-kpi/`.
- 🐳 **Docker Compose** recette/prod (Clarke + sauvegarde nocturne + Caddy HTTPS) ; HTTPS de la recette reporté à l'arrivée du serveur.
- 📘 **Documentation** : `README.md` et **manuel utilisateur** (md + HTML).

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 15:05 · Prise de connaissance et questions de cadrage

- Relecture de toute la documentation (état des lieux, étude technique, cahier des charges, calendrier, fiches, changes F01–F17) et du dépôt `kpi`.
- Décisions de Cécile : Clarke tourne sur son Mac (« macsoline ») en attendant le serveur ; code de l'outil KPI copié dans clarke ; fusion des données KPI + Fotostudio à partir de F11, au cas par cas ; connexion MCP Fotostudio à envisager via un agent IA type Claude ; intégration de l'app « Mes actions » au tableau de bord unifié (option a : actions exécutées par l'agent IA de clarke), avec mise à jour du change F11 le moment venu ; recettes non techniques pour Cécile, partie technique validée par Jérémy ; tags `vAAAAMMJJTHHMM`, une version par fonctionnalité ; code à la racine du dépôt.

### 15:25 · F01 — implémentation (`feat/F01-socle-technique-bdd`)

- `db/schema.sql` (8 tables A.1, contraintes CHECK, clés étrangères, table technique `utilisateurs`), `app/database.py` (initialisation + migrations `db/migrations/NNNN_*.sql`), `app/models.py` (SQLAlchemy).
- API FastAPI : `GET /health`, `POST /api/v1/auth/jeton`, `GET /api/v1/moi` ; pages `/premiere-connexion`, `/connexion`, `/` (accueil minimal), `/sauvegarder` ; redirection HTTPS en prod.
- `app/services/sauvegarde.py`, `outils/sauvegarde.py` (`--boucle` à 02:00), `outils/restaurer.py`, `outils/generer_html.py`.
- `Dockerfile`, `docker-compose.yml`, `deploiement/Caddyfile`, `env/{dev,recette,prod}.env.example`, `Clarke.command` (port 8420).
- 25 tests automatisés (pytest) au vert. Construction de l'image Docker non vérifiable depuis l'environnement de développement (registres inaccessibles) : à vérifier sur le serveur.

### 15:30 · Installation sur le Mac de Cécile

- Paquet `clarke.bundle` + `Installer Clarke.command` déposés dans `Bureau/Clarke - installation` ; Clarke installé dans `~/Clarke`.

### 16:29 · Recette F01 validée par Cécile

- 6 tests métiers passés : installation et ouverture, choix du mot de passe (contrôles de longueur et de confirmation), 8 tables prêtes, connexion/déconnexion et mauvais mot de passe, sauvegarde manuelle, fermeture et relance.

### 16:30 · Archivage du change F01

- `openspec archive` → `openspec/changes/archive/2026-12-17-f01-socle-technique-bdd`, spec `openspec/specs/socle-technique` créée ; `openspec validate --specs --strict` OK. Tâche 4.3 (HTTPS de la recette) reportée à la mise en place du serveur.

</details>

## v20261217T1313 — Le 17/12/2026

L'**outil à réaliser est nommé « clarke »** : toutes les références à l'ancien nom « cœur / cœur-métier » dans la documentation et les spécifications OpenSpec sont remplacées par « clarke » (domaine `clarke.cecileplessis.com`, arborescence `clarke/`, libellés, tableaux et diagrammes). Le nom est désormais noté dans `AGENTS.md` et dans le glossaire.

- 🏷️ **Nom de l'outil fixé à « clarke »** : `documentation/` (md + HTML) et `openspec/changes/` mis à jour — environ 290 références renommées ; l'historique du CHANGELOG est conservé tel quel.
- 🧭 **Emplois génériques du mot « cœur » conservés** : « cœur du système », « cœur du métier » (métier de photographe), « briques cœur », « cœur de cette chaîne » désignent des concepts, pas l'outil.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 13:10 · Renommage « cœur / cœur-métier » → « clarke » dans toute la documentation

- Recensement : 294 occurrences de « cœur / coeur » dans ~60 fichiers (`documentation/` md + HTML, `openspec/changes/` F01–F17, CHANGELOG).
- Remplacement des références à l'outil : « cœur métier » → « clarke », `coeur.cecileplessis.com` → `clarke.cecileplessis.com`, `coeur-metier/` → `clarke/`, identifiants Mermaid `coeur`/`Coeur`/`coeurB`/`coeurC` → `clarke`/`Clarke`/`clarkeB`/`clarkeC`, et tous les « cœur » isolés désignant l'outil (53 + 41 fichiers modifiés, puis polissage « du clarke » → « de clarke »).
- Conservés tels quels : « cœur du système », « cœur du métier » (fiche F, sens photographique), « briques cœur libres », « cœur de cette chaîne » — emplois génériques ne désignant pas l'outil.
- Historique du CHANGELOG (entrées des 14–16/12) non réécrit : une entrée est un journal, on y ajoute celle-ci plutôt que de réécrire le passé.
- Nom « clarke » enregistré dans `AGENTS.md` (objectif du projet) et dans le glossaire (entrée `#clarke`, md + HTML).

</details>

## v20261216T2305 — Le 16/12/2026

Intégration des règles de gestion des skills `traiter-demande` et `publier-version` dans l'**AGENTS.md** : la section « Gestion des branches et workflow git » est réécrite en trois volets — workflow d'une demande de développement, publication d'une version et règles de sécurité git.

- 🔀 **Workflow d'une demande de développement enrichi** : arbre propre avant branchage, branche dédiée depuis `develop` (fusion de `origin/develop`), spécification OpenSpec d'abord (`openspec-propose` → commit `docs` → `openspec-update-change` si ajustement), implémentation (`openspec-apply-change`), tests automatisés + recette Cécile, documentation à jour, commit d'implémentation suffixé `@FXX`, archivage (`openspec-archive-change` + `openspec validate --specs --strict`), entrée CHANGELOG, push, merge sur `develop` et suppression de la branche.
- 🏷️ **Publication de version avec contrôles préalables** : numéro `AAAAMMJJTHHMM` strictement postérieur au dernier tag et inexistant en local comme à distance, arbre propre, balises du CHANGELOG équilibrées, mise en version du CHANGELOG, merge `develop` → `main`, tag annoté poussé puis vérifié (le tag doit désigner le commit de `origin/main`), nettoyage final.
- 🛡️ **Règles de sécurité git** : jamais de `git branch -D`, jamais de force push, jamais de tag publié supprimé ou déplacé ; en cas d'échec, s'arrêter et proposer une correction ; reprise après interruption de session en déduisant l'étape atteinte de l'état du dépôt.
- 🧭 **Choix tranchés avec Jérémy** : versions `AAAAMMJJTHHMM` conservées (le semver `X.Y.Z` des skills génériques n'est pas adopté), agent autonome sur git (commit, push, merge, tag) ; les règles du présent AGENTS.md priment sur toute skill externe décrivant un workflow équivalent.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 23:05 · Intégration des skills `traiter-demande` et `publier-version` à AGENTS.md

- Lecture des skills utilisateurices `~/.vibe/skills/traiter-demande` (workflow complet d'une demande : branche → spécification OpenSpec → implémentation → tests → finalisation → merge → nettoyage) et `~/.vibe/skills/publier-version` (publication en 7 étapes : contrôles, mise en version du CHANGELOG, merge vers la branche principale, tag annoté, nettoyage).
- Choix d'intégration : AGENTS.md (fichier injecté dans le contexte de tout agent IA travaillant sur le dépôt, quel que soit l'outil) plutôt qu'une copie des skills dans le projet ; les skills génériques restent disponibles pour d'autres projets.
- Adaptations aux conventions du projet : versions `AAAAMMJJTHHMM` au lieu de `X.Y.Z`, branches `main`/`develop` au lieu de `master`, nommage `feat/FXX-nom` au lieu de `<type>-<us>-<nom>-<matricule>`, exécution des commandes git par l'agent (pas de mode pas-à-pas ni de merge request manuelle), suffixe `@FXX` en lieu et place de `@<us>`.
- `git status --short` : arbre propre sur la branche `modif-agents` avant l'édition.

### 23:40 · Publication de la version v20261216T2305

- Mise en version du CHANGELOG (md + HTML) : entrée du jour titrée `v20261216T2305`, commit sur `develop`, merge `develop` → `main`, tag annoté `v20261216T2305` sur `main`. Première version publiée du dépôt : elle couvre l'étude technique complète (cahier des charges v20261214T2353, calendrier d'implémentation v20261215T0011, spécifications OpenSpec F01–F17, règles de workflow git).

</details>

## Le 15/12/2026

Rédaction du **calendrier d'implémentation v20261215T0011** à destination de l'agent IA constructeur : 17 fonctionnalités (F01–F17) découpées en 4 phases, chacune avec spécification OpenSpec, implémentation, cas de tests et validation Cécile entre chaque. Matrice de dépendances fournie.

- 📅 **Calendrier d'implémentation v20261215T0011** créé (md + HTML) : mode d'emploi OpenSpec (new → apply → tests → validation → archive), 17 fonctionnalités détaillées (spec, tests, dépendances, priorité S/C/W), matrice de dépendances (Mermaid), checklist agent IA.
- 📐 **AGENTS.md** : nouvelles règles de workflow git — implémentation (branche dédiée depuis main + merge develop, travail dans la branche, commit+push après tests, merge sur develop) et publication de version (numéro AAAAMMJJTHHMM, regroupement CHANGELOG, commit develop, merge develop→master, tag sur master).
- 🧪 **Spécifications OpenSpec F01–F17 rédigées** : un change OpenSpec complet par fonctionnalité du calendrier (proposal, specs, design, tasks) — 19 capacités, 90 exigences et 176 scénarios testables reprenant les cas de tests du calendrier ; validation stricte OK pour les 17.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 13:25 · Spécifications OpenSpec F01–F17 — les 17 changes de développement rédigés

- `openspec/` : initialisation OpenSpec à la racine du dépôt (schéma spec-driven, langue française) + 17 changes `f01-…` à `f17-…`, un par fonctionnalité du calendrier d'implémentation. Chaque change contient `proposal.md` (pourquoi, quoi, capacités, impact et dépendances FXX), `specs/<capacité>/spec.md` (exigences SHALL/MUST + scénarios WHEN/THEN testables, cas d'erreur compris), `design.md` (choix techniques, alternatives rejetées, risques) et `tasks.md` (checklist de tâches vérifiables + workflow follow-up : cas de tests à Cécile, recette signée, archivage, commit `feat: FXX … (@FXX)`).
- 19 capacités couvertes : `socle-technique`, `clients`, `demandes`, `factures`, `comptabilite`, `kpi`, `hub-automatisation`, `agent-ia`, `flux-demande-site`, `flux-facture-compta`, `tableau-de-bord`, `oeuvres`, `planning-hebdo`, `alertes-rdv`, `relance-fidelisation`, `recap-kpi-hebdo`, `rappel-cheque`, `performance`, `documentation-livrable`.
- Bilan : 90 exigences, 176 scénarios, validation `openspec validate --changes --strict` 17/17 OK. F01 rédigée en référence, F02–F17 rédigées phase par phase en parallèle puis passées en revue. Branche de travail : `docs/specifications-openspec`.
- `.agents/` et `.vibe/` : 7 skills OpenSpec projet installés par `openspec init` (new, apply, continue, ff, verify, archive, bulk-archive).

### 00:45 · Règles de workflow git affinées (validation des propositions)

- AGENTS.md : corrections — branche créée depuis `develop` (pas `main`), nommage `feat/FXX-nom`/`fix/`/`docs/`, tests = unitaires + recette Cécile, merge develop + push + suppression de la branche, publication sur `main` (pas `master`) avec tag annoté `vAAAAMMJJTHHMM` et entrée CHANGELOG titrée du numéro de version. Revue de code par Jérémy retirée du workflow (validation utilisateur).

### 00:30 · Règles de workflow git et de publication de version

- AGENTS.md : remplacement de l'ancienne section « Gestion des branches » (branche main unique) par deux nouvelles sections — **Règles d'implémentation** (branche dédiée depuis main + merge develop, travail dans la branche, commit+push après tests, merge sur develop+push) et **Règles de publication d'une version** (numéro AAAAMMJJTHHMM, regroupement entrées CHANGELOG sous ce numéro, commit sur develop, merge develop→master+push, tag version sur master).

### 00:15 · Calendrier d'implémentation v20261215T0011

- `documentation/calendrier-implementation.md` (+ HTML) : calendrier détaillé pour l'agent IA constructeur, établi à partir du cahier des charges v20261214T2353. 4 phases : Phase 1 cœur métier (F01 socle+BDD, F02 clients, F03 demandes, F04 factures+écritures auto, F05 compta URSSAF, F06 KPI), Phase 2 hub+IA (F07 Activepieces+MCP, F08 agent IA interchangeable, F09 flow demande auto, F10 flow facture auto, F11 dashboard, F12 œuvres), Phase 3 tâches planifiées (F13 planning hebdo, F14 alertes RDV, F15 relance 1 an, F16 récap KPI + rappel chèque), Phase 4 rodage (F17 recette globale). Chaque fonctionnalité : spec OpenSpec, implémentation, cas de tests, validation Cécile, archivage. Matrice de dépendances Mermaid + checklist agent IA.

</details>

## Le 14/12/2026

Poursuite des entretiens avec Cécile : les **fiches J, K et L** sont complétées, les **questions transverses** sont remplies — le recueil des cas d'utilisation est terminé 🎉. Le **cahier des charges** est rédigé (version `20261214T2353`) sur la base de la piste C recommandée par l'étude technique.

- 📋 **Cahier des charges v20261214T2353** créé (md + HTML) : architecture piste C (cœur métier sur mesure + Fotostudio conservé + hub Activepieces + agent IA interchangeable), spécifications fonctionnelles issues des fiches A–L, planning en 4 phases sur 5 à 8 mois, budget ≈ 250–950 € de réalisation et ≈ 750–1 400 €/an d'exploitation.

- ✍️ **Fiche J « Photographie artistique » remplie** avec Cécile (md + HTML) : ventes d'œuvres par relations humaines sans formalisme (facturation via Fotostudio), comptabilité URSSAF artiste sur vieux fichier Excel mal tenu, veille automatique des expositions souhaitée, priorité **W** (souhaitable).
- ✍️ **Fiche K « Pilotage et KPI » remplie** avec Cécile (md + HTML) : chiffres éparpillés entre Excel, KPI et Fotostudio, besoin d'un endroit unique pour tout regrouper + alertes sur ce qui ne va pas, priorité **C** (important) — toutes les semaines.
- ✍️ **Fiche L « Tâches récurrentes et planifiées » remplie** avec Cécile (md + HTML) : planning hebdomadaire sur papier + coche dans Fotostudio + Google Agenda, risque d'oubli de RDV, planning auto souhaité, priorité **C** (important) — tous les jours.
- 🧰 **Questions transverses remplies** (md + HTML) : anti-but = ne pas perdre de temps, notifications dans l'appli avec récap hebdo, tout conserver indéfiniment, saisonnalité forte en été / creuse en janvier–mars.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 14:30 · Annexe A — détails d'implémentation ajoutée au CdC

- `cahier-des-charges.md` (+ HTML) : annexe technique complète — schéma BDD (8 tables, ERD Mermaid), API REST (11 endpoints avec payloads), 9 écrans utilisateur, 7 flows Activepieces (F1–F7), 3 prompts agent IA versionnés, arborescence du code, 3 environnements (dev/recette/prod) + déploiement Docker, 2 séquences de flux de données (Mermaid sequenceDiagram).

### 14:00 · CdC enrichi — gouvernance, recette, périmètre, doc livrable (objectif 10/10)

- `cahier-des-charges.md` (+ HTML) : ajout des sections manquantes — périmètre/hors périmètre v1, critères d'acceptation et recette par phase (tests mesurables + anti-but vérifié), gouvernance (rôles Cécile/Jérémy/agent IA + rituel hebdo), spécifications techniques (stack, sécurité, sauvegardes), documentation livrable, et « concrètement pour Cécile » phase par phase.

### 23:55 · Cahier des charges v20261214T2353 rédigé

- `documentation/cahier-des-charges.md` (+ HTML) : cahier des charges complet de la refonte du SI, versionné `20261214T2353`, retenant la **piste C (architecture mixte)** — cœur métier sur mesure (compta, charges, KPI, demandes, socle KPI existant) + Fotostudio conservé + site WordPress conservé + hub Activepieces (libre, MIT) + agent IA interchangeable (MCP / API OpenAI). Contenu : contexte, architecture, exigences transverses (Apple, open source, tâches planifiées, RGPD, SEO, notifications), spécifications fonctionnelles détaillées par domaine issues des fiches A–L avec priorités S/C/W, planning en 4 phases (cœur métier → hub+IA → tâches planifiées → rodage, 5 à 8 mois à temps partiel), budget (≈ 250–950 € de dépense réelle, ≈ 750–1 400 €/an), risques et mitigations. Prochaine étape : validation par Cécile puis démarrage Phase 1.

### 12:00 · Affinage qualité 10/10 — recoupements, chiffres concrets, précisions

- `index.md` (+ HTML) : nouvelle section « Recoupements transversaux » listant les douleurs qui reviennent dans plusieurs fiches (double saisie Fotostudio→Excel en C/D/K, comptabilité manuelle en D/H/J, factures manuelles en D/G, oublis en E/I/L, chiffres éparpillés en K) — une seule solution pourrait les couvrir.
- `fiche-l.md` (+ HTML) : « je ne sais pas » reformulé en proposition concrète (planning auto depuis les RDV, tâches pré-cochées).
- `fiche-k.md` (+ HTML) : chiffres concrets ajoutés (CA du mois vs année précédente, nombre de demandes).
- `fiche-j.md` (+ HTML) : « vieux Excel mal tenu » précisé (onglets en doublon, formules cassées, totaux incohérents).
- `questions-transverses.md` (+ HTML) : notifications précisées (récap hebdo + alerte iPhone RDV < 1h + relance client en retard).

### 11:30 · Questions transverses remplies avec Cécile

- `questions-transverses.md` (+ HTML) : réponses de Cécile intégrées — anti-but : « que l'outil me fasse perdre du temps » ; notifications : dans l'application avec récap hebdomadaire ; données : tout conserver tout le temps, exports à voir plus tard ; saisonnalité : fort en été, creux en janvier–février–mars. Date de session : 14/12/2026.

### 11:00 · Fiche L remplie avec Cécile — recueil des cas d'utilisation complet 🎉

- `fiche-l.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Tâches récurrentes et planifiées » — déclencheur : chaque semaine, dressage du planning (séances + communication). Aujourd'hui : agenda papier + coches dans Fotostudio, RDV auto dans Fotostudio ou Google Agenda. Douleur : risque d'oubli de RDV (rattrapé par notification Google Agenda). Version minimale : à creuser. Automatisation souhaitée : planning généré automatiquement. Fréquence : tous les jours, papier puis Mac/iPhone. Exception : RDV ratés. Priorité **C** (important). Date de session : 14/12/2026.
- **Échauffement + fiches A à L : le recueil est complet.**

### 10:30 · Fiche K remplie avec Cécile

- `fiche-k.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Pilotage et KPI » — déclencheur : besoin de connaître le CA ou de comparer avec l'année précédente. Aujourd'hui : consultation du fichier Excel de suivi + outil KPI (+ Fotostudio parfois). Douleur : chiffres éparpillés dans plusieurs outils, ne sait pas quoi regarder. Version minimale : un endroit qui regroupe tous les chiffres. Automatisation souhaitée : alerte sur ce qui ne va pas + conseils d'amélioration. Fréquence : toutes les semaines, sur Mac. Exception : chiffres incohérents = stress. Priorité **C** (important). Date de session : 14/12/2026.

### 10:00 · Fiche J remplie avec Cécile

- `fiche-j.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Photographie artistique — collections, expositions, ventes d'œuvres » — déclencheur : exposition via connaissances (candidatures infructueuses), vente d'œuvre au vernissage ou via galerie. Aujourd'hui : relaciones humaines, pas d'outil, seule la facturation passe par Fotostudio. Douleur : comptabilité URSSAF artiste sur un vieux fichier Excel mal tenu. Version minimale : un outil de comptabilité fiable. Automatisation souhaitée : veille automatique des opportunités d'expo avec envoi de candidatures. Fréquence : aucun rythme particulier, sur Mac. Exception : mauvaise gestion de la comptabilité. Priorité **W** (souhaitable). Date de session : 14/12/2026.

</details>

## Le 13/12/2026

Ajout d'une **contrainte forte** pour la solution (open source et gratuit au maximum 🌱) et poursuite des entretiens avec Cécile : les **fiches B, C, D, E, F, G, H et I** sont complétées, l'échauffement et la fiche A reçoivent leur date de session.

- 📐 **AGENTS.md** : nouvelle section « Outils open source et gratuits » — priorité aux solutions libres, auto-hébergeables et sans coût de licence ; un outil payant n'est envisagé qu'en dernier recours, avec justification explicite.
- 🛠️ **Étude technique** (md + HTML) : nouvelle exigence transverse « open source et gratuit au maximum » commune aux trois pistes, aux côtés de l'agent IA interchangeable.
- ✍️ **Fiche B « Demande entrante » remplie** avec Cécile (md + HTML) : demande reçue par WhatsApp le 09/12, réponse manuelle sans gabarit, priorité **W** — le même besoin se retrouve sur Instagram (messages trop longs à couper).
- ✍️ **Fiche C « Qualifier, devis, RDV » remplie** avec Cécile (md + HTML) : double saisie Fotostudio → KPI comme douleur principale, saisie automatique souhaitée + brouillon de réponse, priorité **S** (bloquant) — 2 demandes/semaine.
- ✍️ **Fiche D « Contrat et acompte » remplie** avec Cécile (md + HTML) : gestion de facture éclatée entre Fotostudio, Excel (suivi, cotisations, charges) et impression papier, priorité **S** (bloquant) — au moins 1 fois/semaine.
- ✍️ **Fiche E « Séance — préparation, déplacement » remplie** avec Cécile (md + HTML) : check-list matériel (batteries, cartes, optiques, studio/extérieur), point météo, déroulé de séance depuis le questionnaire client, priorité **C** (important) — 1 fois/semaine.
- ✍️ **Fiche F « Post-traitement et galerie » remplie** avec Cécile (md + HTML) : workflow Photomechanic → LR → Evoto/Photoshop → Fotostudio (galerie) → mail + diaporama, traitement pénible (20 min à 3h) et copie SD risquée, priorité **C** (important) — 1 fois/semaine.
- ✍️ **Fiche G « Facturation et paiement » remplie** avec Cécile (md + HTML) : acompte à la réservation et solde le jour de la séance (pas d'envoi de facture), factures manuelles pour cartes cadeaux et produits, facture de solde à créer automatiquement souhaitée, priorité **W** (souhaitable) — 1 fois/semaine.
- ✍️ **Fiche H « Comptabilité, charges, déclarations » remplie** avec Cécile (md + HTML) : déclaration trimestrielle URSSAF, calcul manuel dans Excel + carnet, risque d'erreur de saisie, déclaration automatique souhaitée, priorité **C** (important) — 4 fois/an.
- ✍️ **Fiche I « Fidélisation » remplie** avec Cécile (md + HTML) : mail programmé pour les 1 an du bébé avec offre de tirage, ajustements manuels (prénom, sexe), envoi automatique souhaité si personnalisation possible, priorité **W** (souhaitable) — 1 fois/mois.
- ✍️ **Échauffement et fiche A** : date de session renseignée (12/12/2026).

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 21:45 · Refonte rédactionnelle des fiches renseignées (échauffement, A–I) — qualité 10/10

- Toutes les fiches (md + HTML) : réponses condensées et fluidifiées, « pourquoi » ajouté derrière chaque priorité (ex. « S — bloquant : sans suivi KPI, je perds la trace des demandes »), « rien de pénible » creusé (fiche I : risque d'oubli = opportunité manquée), ton uniforme à la première personne. Objectif : fiches lisibles en diagonale, actionnables pour la suite de l'étude.

### 21:30 · Relecture des fiches renseignées (échauffement, A–I) — première personne

- Échauffement et fiche A (md + HTML) : correction de passages à la troisième personne — « Cécile a des séances » → « j'ai des séances », « Cécile essaie » → « j'essaie », « Elle répond » → « je réponds », « Elle prépare » → « je prépare », « Cécile ne fait pas de publication » → « je ne fais pas de publication ». Les fiches B à I étaient déjà conformes (réponses de Cécile bien à la première personne).

### 21:15 · Fiche I remplie avec Cécile

- `fiche-i.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Fidélisation — relances, anniversaires, newsletter, bons cadeaux » — déclencheur : le temps (pour les 1 an du bébé). Aujourd'hui : essai d'envoi d'un mail programmé via Fotostudio offrant un tirage si séance réservée dans les 3 mois. Douleur : rien de pénible. Version minimale : les mails sont déjà programmés dans Fotostudio mais pas envoyés automatiquement car ajustements manuels (prénom, sexe du bébé). Automatisation souhaitée : le mail pourrait partir tout seul si on trouve un moyen d'ajuster le message. Fréquence : 1 fois/mois, sur Mac. Exception : parfois j'oublie de les envoyer. Priorité **W** (souhaitable). Date de session : 13/12/2026.

### 19:45 · Fiche H remplie avec Cécile

- `fiche-h.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Comptabilité, charges, déclarations » — déclencheur : fin de trimestre (mois 4, 7, 10, 1). Étapes : surlignage des lignes du trimestre dans Excel (tableau cotisations), calcul du total noté dans un carnet, déclaration sur le site de l'URSSAF (vérification « Prestations artisanales »), saisie de l'opération dans les comptes (Excel). Douleurs : refaire la somme manuellement, site URSSAF peu ergonomique. Risque : se tromper dans les sommes déclarées. Version minimale : tout doit être fait. Automatisation souhaitée : calcul du montant à déclarer, ajout dans les comptes, déclaration URSSAF si possible. Fréquence : 4 fois/an, sur Mac. Exception : site URSSAF parfois inaccessible. Priorité **C** (important). Date de session : 13/12/2026.

### 19:30 · Fiche G remplie avec Cécile

- `fiche-g.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Facturation et paiement — relances, impayés » — déclencheur : acompte à la réservation, solde le jour de la séance (pas d'envoi de facture). Facture d'acompte créée automatiquement dans Fotostudio à l'acceptation du devis, facture de solde créée au moment de l'envoi du mail de rappel. Douleurs : cartes cadeaux et vente de produits nécessitent une facture manuelle. Version minimale : situation déjà satisfaisante (les particuliers se moquent d'avoir la facture). Automatisation souhaitée : facture de solde créée automatiquement. Fréquence : 1 fois/semaine, sur Mac. Exceptions : photos d'identité (facture mensuelle groupée), commandes de produits (facture manuelle). Priorité **W** (souhaitable). Date de session : 13/12/2026.

### 11:30 · Relecture et corrections des fiches complétées (échauffement, A–F)

- Fiches B à F (md + HTML) : correction des coquilles et normalisation des noms propres — « Excle » → « Excel », « annulés » → « annulée », « evoto » → « Evoto », « photoshop » → « Photoshop », « whatsapp » → « WhatsApp », « iphone » → « iPhone », « instagram » → « Instagram », « gmail » → « Gmail », « fotostudio » → « Fotostudio », « personalise » → « personnalise », « mots clefs » → « mots-clés », « => » → « ≈ ». Fiche B : reformulation de la fréquence (WhatsApp exceptionnel, Instagram fréquent) et du champ « tout seul » (explicité au lieu de « idem »).

### 11:15 · Fiche F remplie avec Cécile

- `fiche-f.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Post-traitement et galerie — livraison, choix photos » — déclencheur : date de séance arrivée. Workflow : vidage carte SD, tri Photomechanic (30 min), mail remerciement via skill Claude (10 min), import LR (10 min), traitement (Evoto/Photoshop, 20 min à 3h), export renommage (1 min), création galerie Fotostudio + import + couverture (15 min), mail à Jérémy pour relecture (2 min), diaporama Claude+Canva (20 min), RDV découverte (45 min–2h) ou envoi galerie par mail (5 min). Douleurs : traitement pénible, Evoto ne transmet pas tous les mots-clés à LR, copie SD risquée. Automatisation souhaitée : traitement + création automatique des collections LR. Fréquence : 1 fois/semaine, sur Mac. Exceptions : panne matérielle (disque, carte), problèmes LR. Priorité **C** (important). Date de session : 13/12/2026.

### 11:05 · Fiche E remplie avec Cécile

- `fiche-e.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Séance — préparation, déplacement » — déclencheur : réservation reçue. Préparation : charge des batteries, vérification/vidage des cartes mémoires, préparation appareils et optiques, choix des décors/flashs (studio) ou itinéraire/météo/sac photo (extérieur), déroulé de séance à partir du questionnaire client. Douleurs : ménage du studio, oublis (batterie, cartes). Version minimale : appareils prêts + déroulé pensé. Automatisation souhaitée : génération automatique du déroulé de séance depuis le questionnaire. Fréquence : 1 fois/semaine, sur Mac. Exception : pas de déroulé pour les mariages (reportage). Priorité **C** (important). Date de session : 13/12/2026.

### 10:56 · Fiche D remplie avec Cécile

- `fiche-d.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Contrat et acompte » — devis signé et acompte reçu via Fotostudio (séance du 21/12/2026), puis gestion de facture éclatée : marquage « réglée » dans Fotostudio, téléchargement PDF, impression 2 exemplaires, saisie manuelle dans Excel (suivi annuel, onglet cotisations, calcul des charges), saisie dans les comptes, rangement papier. Douleur : toute cette chaîne manuelle. Version minimale : une skill Claude qui récupère la facture, note le règlement dans Fotostudio et rédige les lignes à copier/coller dans Excel. Automatisation souhaitée : tout automatique dès réception du paiement (sauf rangement papier). Fréquence : au moins 1 fois/semaine, sur Mac et iPhone. Exceptions : oubli de saisie faussant le suivi, paiements par chèque sans rappel de dépôt. Priorité **S** (bloquant). Date de session : 13/12/2026.

### 10:48 · Fiche C remplie avec Cécile

- `fiche-c.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Qualifier, devis, rendez-vous » — demande reçue via le formulaire du site, notification Gmail mais mail reçu dans Fotostudio, réponse préparée depuis un modèle Fotostudio avec liens (page séance, réservation en ligne, créneau téléphonique), puis saisie manuelle dans l'outil KPI (douleur : la double saisie). Version minimale : saisie automatique dans l'outil de suivi quand la demande arrive par Fotostudio. Automatisation souhaitée : brouillon de réponse automatique en attente de relecture. Fréquence : 2 fois/semaine, sur Mac. Exceptions : mail invisible dans Gmail (arrive seulement dans Fotostudio), mail de réponse non reçu par le prospect. Priorité **S** (bloquant). Date de session : 13/12/2026.

### 10:41 · Fiche B remplie, dates de session renseignées

- `fiche-b.md` : réponses de Cécile intégrées pour le moment « Demande entrante » — réception d'un message WhatsApp d'une connaissance (09/12/2026), réponse manuelle sans gabarit (douleur : tout rédiger à la main), demande d'un brouillon WhatsApp relisable (version minimale), même besoin sur Instagram avec limite de longueur des messages, priorité **W** (souhaitable). Date de session : 13/12/2026.
- `echauffement.md` et `fiche-a.md` : date de session renseignée (12/12/2026).

### 10:31 · Open source et gratuit au maximum

- AGENTS.md : nouvelle section « Outils open source et gratuits » consignant que la solution retenue doit utiliser au maximum des outils open source et gratuits (composants libres, auto-hébergeables, sans licence payante), un outil payant n'étant envisagé qu'en dernier recours justifié.
- Étude technique (md + HTML) : ajout d'une seconde exigence transverse 🆓 « open source et gratuit au maximum » commune aux trois pistes (A, B, C), placée après l'exigence « agent IA interchangeable » — briques cœur en logiciels libres (ex. Activepieces, licence MIT), SaaS propriétaires existants conservés mais aucune nouvelle brique payante sans justification, objectif de minimisation du coût annuel récurrent et de maîtrise des outils.

</details>

## Le 12/12/2026

Une grosse journée de lancement du projet 🚀 : l'état des lieux du système d'information est créé et enrichi au fil des retours de Cécile, l'étude technique compare trois pistes, et le socle documentaire se met en place.

- 📄 **État des lieux du SI** créé (md + HTML) : entreprise, une douzaine d'outils, constats, besoins — puis enrichi : Gmail, connecteurs MCP, écosystème 100 % Apple, Word, Google My Business, usage réel de Metricool, clients de retouche photo, besoin SEO.
- 🛠️ **Étude technique** créée : 3 pistes (A interconnexion, B outil unique, C mixte) avec points forts/faibles, durées et coûts — recommandation de la piste C ; n8n remplacé par Activepieces, replis de détail des coûts annuels, tarifs « abonnement chat vs API agent », contraintes OVH mutualisé / Thrive Architect.
- 📖 **Glossaire** créé et enrichi au fil de l'eau : 25 termes en langage courant, liés depuis tous les documents.
- 📋 **Recueil des cas d'utilisation** : guide d'entretien (md + HTML) puis 30 fiches individuelles dans un sous-dossier dédié.
- 🗺️ **Planification de la migration C→B** créée : 5 jalons, 5 à 10 mois, 300 à 1 050 € de réalisation, 300 à 600 €/an ensuite.
- 📐 **AGENTS.md** consolidé : style de rédaction, replis, glossaire, écosystème matériel, hébergement, connecteurs MCP, tâches planifiées, agent IA interchangeable, équipe de réalisation, commits à chaque étape.
- 📝 **CHANGELOG mis en forme** : résumé + détails en repli, puis passage à **une entrée maximum par jour** (résumé de 20 lignes maximum, détails horodatés en repli).
- ✍️ **Premières fiches d'entretien remplies** avec Cécile : échauffement (semaine type, saison mariages, origine des demandes) et fiche A « Attirer » (story Instagram cartes de Noël, workflow Canva/Photoshop/Instagram) — md + HTML.

<details>
<summary>🔎 Le détail des changements de la journée (horodaté)</summary>

### 23:15 · Normes légales de facturation — piste B

- Étude technique (md + HTML) : la piste B (outil unique sur mesure) mentionne désormais explicitement les **normes légales de facturation** applicables en micro-entreprise — nouveau point faible ⚖️ + repli détaillé (mentions obligatoires, numérotation séquentielle, TVA franchise de base, archivage 10 ans, facturation électronique progressive).

### 23:10 · Metricool en version gratuite

- État des lieux (md + HTML) : précision ajoutée — l'abonnement Metricool actuel est la **version gratuite** (1 marque), mentionnée dans le tableau des outils et le paragraphe détaillé.

### 23:02 · Fiches échauffement et A remplies avec Cécile

- `echauffement.md` (+ HTML) : réponses de Cécile intégrées — semaine type sans régularité (articulée autour des séances), semaine en pleine saison mariages (25 h de traitement, visionnage à 1 mois et demi), origine des 10 dernières demandes (formulaire de contact, site trouvé via Google), bonne/mauvaise semaine.
- `fiche-a.md` (+ HTML) : réponses de Cécile intégrées pour le moment « Attirer » — story Instagram cartes de Noël (vidéo sapin + visuel carte cadeau), workflow multi-outils (Claude → Canva → Photoshop → Photos → Instagram) avec programmation manuelle à 7:00, douleur : trop d'étapes et impossibilité de programmer des stories avec liens, priorité **S** (bloquant).
- Corrections orthographe : « Canva », « Photoshop », « Instagram », « Google », « Quelques jours se sont passés ».

### 22:45 · Une entrée maximum par jour

- CHANGELOG (md + HTML) : restructuration — **une entrée maximum par jour**, avec un **résumé de 20 lignes maximum** et **tous les détails horodatés en repli** ; les entrées horaires précédentes deviennent des sections du repli du 12/12/2026. Règle consignée dans AGENTS.md.

### 22:30 · Règle de contribution au CHANGELOG

- AGENTS.md (section « Suivi des changements ») : **relire `CHANGELOG.md` juste avant d'écrire dedans** — le fichier peut être accédé et modifié par d'autres outils entre deux de nos modifications ; ne jamais repartir d'une version en cache ou en mémoire.

### 22:25 · Mise en forme du CHANGELOG

- CHANGELOG (md + HTML) : chaque entrée comportait **une phrase de résumé** (50 mots maximum) suivie de sa **liste de détails masquée dans un repli** (`<details>` en markdown et en HTML).
- Ordre chronologique décroissant vérifié et corrigé : l'entrée « 18:41 » (étude technique OVH / Thrive Architect) était apparue **sous** les entrées « 18:25 » à « 18:04 » ; elle a été remise en tête.
- Style des replis de la version HTML aligné sur celui des autres documents (charte du projet).

### 18:41 · Étude technique : OVH mutualisé et Thrive Architect

- Étude technique (md + HTML) : prise en compte de l'hébergement **OVH mutualisé** et de **Thrive Architect** — nouvelle hypothèse « Site web existant » dans le repli des hypothèses (le serveur mutualisé ne peut pas héberger le hub ni l'outil sur mesure, qui auront leur propre serveur) ; piste A : le site reste à l'identique, rien à migrer ; piste B : l'outil unique aura son propre serveur et un nouveau point faible (refonte éventuelle du site = reconstituer les pages Thrive Architect).

### 18:25 · Besoin SEO

- État des lieux (md + HTML) : nouveau besoin ajouté à la cible — l'outil devra **maintenir le référencement naturel (SEO) du site Internet à jour**. Nouveau terme « SEO / référencement naturel » ajouté au glossaire (md + HTML, 25 termes au total), lié depuis l'état des lieux.

### 18:20 · Clients de retouche photo

- État des lieux (md + HTML) : ajout des **clients lourds de retouche photo** dans la carte des outils — DesignCraft, Lightroom, Photoshop, Evoto, Photomecanic, XnConvert (installés sur le Mac Studio, « labo photo » local non remis en cause par la refonte).

### 18:15 · Word

- État des lieux (md + HTML) : ajout de **Word** dans la carte des outils — Cécile y mémorise les réponses rédigées par Claude, les imprime et les conserve sur papier sur son bureau (mémoire physique des meilleures réponses IA).

### 18:10 · Usage réel de Metricool

- État des lieux (md + HTML) : précision sur l'usage de **Metricool** — utilisé uniquement pour **Google My Business et Pinterest**, pas pour Instagram ni Facebook (tableau, schéma Mermaid/SVG et repli de détail corrigés).

### 18:04 · Google My Business

- État des lieux (md + HTML) : ajout de **Google My Business** dans la carte des outils — fiche d'établissement Google (visibilité Google Maps, recherche locale, avis clients) ajoutée au tableau des outils, au schéma Mermaid et au repli de détail.

### 17:45 · Consignation OVH + Thrive Architect

- Consignation de l'hébergement du site : **OVH, serveur mutualisé**, et de la mise en page réalisée avec **Thrive Architect** (extension WordPress de construction de pages) — AGENTS.md (section « Intégrations existantes ») et état des lieux (md + HTML). Deux nouveaux termes au glossaire (md + HTML) : **hébergement mutualisé** et **Thrive Architect** (24 termes au total), liés depuis l'état des lieux.

### 13:44 · Détail des coûts annuels des pistes A et B

- Étude technique (md + HTML) : ajout des replis « détail des coûts annuels » pour les pistes **A** (≈ 900–1 300 €/an : Fotostudio, Metricool, Canva, Claude Pro, API IA, hub Activepieces gratuit, VPS, domaine) et **B** (≈ 600–1 000 €/an : hébergement, stockage galeries, API IA, Claude Pro, Metricool si conservé, Canva, domaine) — la piste C en avait déjà un. Estimation annuelle de la piste A ajustée en conséquence (900 à 1 300 €/an, comparatif mis à jour).

### 13:42 · Fiches individuelles des cas d'utilisation

- Recueil des cas d'utilisation : les parties à compléter sont sorties du guide d'entretien dans un sous-dossier dédié **`documentation/fiches-cas-utilisation/`** (30 fichiers, md + HTML chacun) — `index.md` (schéma des moments A–L + table des liens), `echauffement.md`, `questions-transverses.md` et les 12 fiches `fiche-a.md` à `fiche-l.md`, chacune avec sa trame à remplir (déclencheur, étapes, douleurs, version minimale, automatisation, fréquence, appareil, exceptions, priorité S/C/W/Won't) et ses amorces. Le guide `cas-utilisation-entretien.md` (+ HTML) conserve l'intro, les règles d'or, la fiche type et pointe désormais vers les fiches individuelles.

### 13:38 · Abonnement chat vs API agent

- Étude technique (md + HTML) : nouveau repli « abonnement chat vs API agent — tarifs décembre 2026 » détaillant la différence entre l'abonnement conversationnel (Mistral Le Chat Pro 14,99 €/mois, Claude Pro ~20 $, ChatGPT Plus ~20 $, Gemini Advanced 21,99 €) et l'API agent facturée au token (Claude Haiku 5.5 / Mistral Small 4 / GPT-4o-mini ≈ 1 €/an à l'usage prévu, Sonnet ≈ 35 €/an, Opus ≈ 70 €/an). Poste « API IA » de la piste C revu à ≈ 20–400 €/an (marge haute), total annuel piste C ajusté à ≈ 750–1 400 €/an (md + HTML de l'étude technique et de la migration C→B). Nouveau terme « token » ajouté au glossaire (md + HTML).

### 13:26 · Remplacement de n8n par Activepieces

- Remplacement de **n8n** par **Activepieces** comme hub d'automatisation dans toute la documentation : étude technique (md + HTML), glossaire (md + HTML, entrée `n8n` remplacée par `activepieces`, licence MIT 100 % gratuit en auto-hébergé, support MCP natif), migration C→B (md + HTML). Coûts annuels ajustés : piste A 1 000–1 300 €/an (au lieu de 1 100–1 400), piste C 900–1 400 €/an (au lieu de 1 000–1 500), détail du coût annuel C : Activepieces 0 € (au lieu de ~100–288 € pour n8n).

### 12:21 · Planification de la migration C→B

- Création du document de planification `documentation/migration-c-vers-b.md` + version HTML : effort estimé pour passer de la **piste C (mixte)** à la **piste B (outil unique)** — périmètre du chantier (CRM, agenda, contrats/facturation, galeries, réseaux sociaux), **5 jalons** livrés par ordre de valeur (CRM → agenda → contrats/facturation → galeries → réseaux sociaux → clôture), **délai global 5 à 10 mois** à temps partiel selon le scénario (rapide / nominal / prudent), **coût de réalisation 300 à 1 050 €** (dépense réelle), temps de guidage valorisés 4 000 à 7 000 €, et **coût annuel réduit de 300 à 600 €/an** après migration (point d'équilibre 2 à 3 ans). Risques documentés (stockage galeries, migration données Fotostudio, RGPD, API réseaux sociaux).

### 11:45 · Guide d'entretien des cas d'utilisation

- Création du guide d'entretien `documentation/cas-utilisation-entretien.md` + version HTML : support à remplir avec Cécile pour recenser les **cas d'utilisation minimaux** avant la proposition technique détaillée — règles d'or de l'intervieweur, questions d'échauffement, fiche type (déclencheur, étapes, douleurs, version minimale, fréquence, appareil, exceptions, priorité S/C/W/Won't), 12 moments du métier (A à L, flux principal + transversaux) avec amorces et squelettes de fiche, questions transverses et mode de synthèse attendu.

### 11:40 · Le Mac Studio M2 n'est pas un serveur

- Correction de l'écosystème matériel : le **Mac Studio M2 est un poste client et de travail**, pas un serveur — le service sera rendu via un **serveur distinct**, peut-être **auto-hébergé à domicile sous Linux**. Clarifié dans AGENTS.md (sections « Écosystème matériel » et « Hébergement »), l'état des lieux et l'étude technique (md + HTML).

### 10:54 · Écosystème 100 % Apple

- Consignation de l'écosystème matériel de Cécile, **100 % Apple** : **iPhone 16 Pro** (nomade) et **Mac Studio M2** (poste principal) — nouvelle section « L'atelier : tout Apple » dans l'état des lieux (md + HTML), hypothèse et option d'hébergement actualisées dans l'étude technique (le Mac Studio M2 comme serveur à domicile ; exigence de compatibilité macOS / iOS), et nouvelle section dans AGENTS.md.

### 10:25 · Présentation des documents HTML

- Présentation des documents HTML : zone d'affichage élargie à **85 % minimum de la largeur** et corps de texte en **17 px** (au lieu de 16) — appliqué aux 4 documents HTML ; règle consignée dans AGENTS.md.

### 10:23 · Audit qualité

- Audit qualité de l'ensemble du travail : vérification des doubles md/HTML, de la validité HTML (équilibre des balises), des ancres et liens vers le glossaire, de la parité et de l'ordre décroissant du CHANGELOG — conformes.
- Corrections issues de l'audit : exemple de timestamp d'AGENTS.md remis sur l'année 2026 (`20261212T0830` au lieu de `20251212T0813`) ; décompte du glossaire corrigé dans le CHANGELOG (20 termes à la création, 21 avec WordPress) ; en-tête de l'état des lieux allégé.

### 10:22 · Tâches planifiées

- Nouvelle exigence consignée : des **tâches planifiées doivent pouvoir être confiées au système** (envois de mails, relances, établissement d'un planning de travail à destination de Cécile, etc.) — ajoutée aux besoins de l'état des lieux (md + HTML), aux principes des pistes A et C de l'étude technique (md + HTML, prises en charge par le hub) et à AGENTS.md.

### 10:21 · Gmail et connecteurs MCP

- État des lieux : ajout de **Gmail** à la liste des outils (échanges avec les client·es et prospects ; utilisé par Fotostudio pour ses messages mis en forme, avec reprise automatique des messages clients et rattachement au dossier). Schéma SVG mis à jour (md + HTML).
- Consignation des **connecteurs MCP de Fotostudio et du site WordPress** (AGENTS.md, état des lieux, glossaire) : le point faible « pas d'API Fotostudio » de l'étude technique est remplacé par ce levier d'automatisation.
- Étude technique (md + HTML) : pistes A et C mises à jour — point fort « connecteurs MCP déjà disponibles », le frein restant porte sur les API réseaux sociaux ; le flux Gmail → Fotostudio alimente le principe de la piste C ; comparatif et conclusion actualisés.

### 10:17 · Ancres du glossaire et liens hypertexte

- Ancres ajoutées dans le glossaire (md : balises `<a id>` ; HTML : `id` sur chaque ligne du tableau) + nouveau terme **WordPress** (21 termes au total).
- Liens hypertexte ajoutés depuis les documents vers les entrées du glossaire : première occurrence de chaque terme technique liée dans l'état des lieux et l'étude technique (md + HTML) — SaaS, API, CRM, KPI, VPS, RGPD, webhook, MCP, n8n, workflow, agent IA, prompt, mémoire, SQLite, GA4, CSV, source de vérité unique, WordPress, auto-hébergement, hub d'automatisation.
- AGENTS.md : la règle glossaire précise la liaison hypertexte de la première occurrence.

### 10:14 · Création du glossaire

- Création du glossaire partagé `documentation/glossaire.md` + version HTML : 20 termes techniques définis en langage courant (SaaS, API, CRM, KPI, VPS, RGPD, webhook, MCP, n8n, etc.), dans le style du projet (ton léger, émoticônes).
- Renvoi vers le glossaire ajouté en tête de l'état des lieux et de l'étude technique (md + HTML).
- AGENTS.md : les documents doivent définir chaque terme trop technique via le glossaire partagé.

### 10:11 · Serveur dédié à domicile

- Information complémentaire intégrée : un serveur dédié à domicile peut être hébergé si besoin. Consignée dans AGENTS.md et dans l'étude technique (hypothèses + note du comparatif) : remplacement possible des VPS, économie de ~100 à 300 €/an de location, seule l'électricité reste, contre maintenance, sauvegardes et accès distant à sécuriser.

### 10:10 · Agent IA interchangeable

- Étude technique : ajout de l'exigence transverse « agent IA interchangeable » — aucune dépendance à un agent plutôt qu'un autre, interface standard, prompts et outils versionnés indépendamment du fournisseur, changement d'agent par simple configuration (md + HTML, avec repli technique sur les moyens concrets : orchestration découplée, API compatibles OpenAI / MCP, couche d'abstraction fournisseur).
- AGENTS.md : consignation de cette exigence.
- AGENTS.md : à chaque étape importante du projet, un commit git associé est réalisé (format conventional commits) ; commit initial du dépôt.

### 10:04 · Équipe de réalisation

- Correction de l'équipe de réalisation : développement majoritairement confié à un agent IA Claude Pro (ou abonnement supérieur si nécessaire), guidé par Cécile et aidé par Jérémy. Mise à jour d'AGENTS.md, des hypothèses et des estimations de `documentation/etude-technique.md` et `.html` (dépense réelle = abonnements + infrastructure ; temps humain de guidage valorisé à titre indicatif ; durées inchangées).
- AGENTS.md : le cahier des charges devra détailler un planning de réalisation pour donner à l'utilisateur·ice une vision globale du projet et de son avancement.

### 08:51 · Style rédactionnel du projet

- Application du nouveau style rédactionnel à tous les documents : ton léger avec émoticônes, schémas et graphiques (Mermaid en markdown, SVG/CSS en HTML), orientation utilisateur·ice (paragraphe « concrètement pour Cécile » par piste), parties techniques masquées dans des replis `<details>`.
- Réécriture de `documentation/etat-des-lieux.md` et `.html` : cartes outils, schéma SVG de l'outillage actuel, workflow visuel, replis techniques.
- Réécriture de `documentation/etude-technique.md` et `.html` : schémas d'architecture par piste, graphique comparatif des coûts, replis techniques (hypothèses, détail des coûts annuels).
- AGENTS.md : ajout de la section « Style de rédaction des documents » (ton léger et émoticônes, lisibilité par schémas, orientation utilisateur·ice, replis pour les parties techniques).

### 08:46 · Création de l'étude technique

- Création de l'étude technique comparative des solutions (`documentation/etude-technique.md` + version HTML) : 3 solutions étudiées (A — interconnexion des outils existants, B — outil unique sur mesure avec agent IA, C — mixte), chacune avec points forts, points faibles, estimation de durée de réalisation (1 personne + 1 agent IA), coût de réalisation et coût annuel ; comparatif synthétique et recommandation de la solution C.
- AGENTS.md : ajout des règles applicables à l'étude des solutions (points forts/faibles, estimations de durée, de coût de réalisation et de coût annuel, avec hypothèses explicites).

### 08:36 · Besoin d'automatisation maximale

- État des lieux : ajout du besoin d'automatisation maximale du workflow de Cécile ; l'intégration d'un agent IA, l'interconnexion des outils existants, ou les deux, sont identifiées comme piste sérieuse.

### 08:30 · Création de l'état des lieux

- Création de l'état des lieux du système d'information (`documentation/etat-des-lieux.md` + version HTML conforme à la charte graphique) : présentation de l'entreprise, inventaire des 10 outils existants, constats et problématiques, besoins identifiés, prochaines étapes.
- Création du présent fichier de suivi des changements.
- Création de la version HTML du CHANGELOG, doublant `CHANGELOG.md`.

</details>
