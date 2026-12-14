# 📅 Calendrier d'implémentation — Refonte du SI Cécile Plessis Photographe

> **Version : `20261215T0011`** — établi à partir du [cahier des charges v20261214T2353](cahier-des-charges.md).
> Destiné à l'agent IA qui construira l'application : suivre ce calendrier étape par étape, avec **spécification OpenSpec → implémentation → cas de tests → validation Cécile** entre chaque fonctionnalité.
> 📖 [Glossaire](glossaire.md) · [Cahier des charges](cahier-des-charges.md) · [Fiches cas d'utilisation](fiches-cas-utilisation/index.md)

---

## 🎯 Mode d'emploi pour l'agent IA

Pour chaque fonctionnalité (F01, F02…) :

1. 📋 **Spécifier** avec OpenSpec (`openspec new change`) : écrire le `proposal.md`, `design.md`, `specs/` et `tasks.md`.
2. 🔨 **Implémenter** (`openspec apply change`) en suivant les tâches du `tasks.md`.
3. 🧪 **Fournir les cas de tests** à Cécile (scénarios concrets, données de test, résultat attendu).
4. ✅ **Valider** avec Cécile : elle exécute les tests, signe la recette de la fonctionnalité.
5. 📦 **Archiver** (`openspec archive change`) une fois validée, puis passer à la suivante.

> ⚠️ **Ne jamais enchaîner deux fonctionnalités sans validation intermédiaire.** Chaque fonctionnalité livrée doit être fonctionnelle de bout en bout.

---

## 🗺️ Vue d'ensemble des phases

```mermaid
flowchart LR
    P1["Phase 1<br/>Cœur métier<br/>F01–F06"] --> P2["Phase 2<br/>Hub + IA<br/>F07–F12"]
    P2 --> P3["Phase 3<br/>Tâches planifiées<br/>F13–F16"]
    P3 --> P4["Phase 4<br/>Rodage<br/>F17"]
```

| Phase | Fonctionnalités | Durée | Cumul |
|---|---|---|---|
| Phase 1 — Cœur métier | F01 → F06 | 10 sem. | ~2,5 mois |
| Phase 2 — Hub + agent IA | F07 → F12 | 10 sem. | ~5 mois |
| Phase 3 — Tâches planifiées | F13 → F16 | 6 sem. | ~6,5 mois |
| Phase 4 — Rodage | F17 | 4 sem. | ~7,5 mois |

---

## 🔨 Phase 1 — Cœur métier (F01–F06)

### F01 — Socle technique + base de données sécurisée

| Étape | Détail |
|---|---|
| Spécification | Projet Python 3.13, BDD SQLite (8 tables du CdC A.1), API REST de base, auth JWT, Docker, environnements dev/recette/prod |
| Implémentation | Structure du dépôt (CdC A.6), `schema.sql`, `models.py`, healthcheck `/health` |
| Cas de tests | 1. `GET /health` retourne `{status:"ok"}` 2. BDD créée avec les 8 tables 3. Docker build + run OK 4. Connexion JWT valide/invalide |
| Validation | Cécile vérifie que l'app démarre et répond |
| Priorité | S — bloquant pour tout le reste |
| Dépendances | aucune |

### F02 — Module clients (CRUD complet)

| Étape | Détail |
|---|---|
| Spécification | CRUD clients (table `clients`), champs : nom, prénom, email, téléphone, type, source, date_naissance, notes. Écran `/clients` avec liste filtrable + recherche |
| Implémentation | Routes `/clients`, service, templates HTML |
| Cas de tests | 1. Créer un client → visible dans la liste 2. Rechercher par nom → filtrage OK 3. Modifier un client → MAJ OK 4. Supprimer → disparition 5. Email invalide → erreur 422 |
| Validation | Cécile crée 5 clients fictifs, teste recherche et filtres |
| Priorité | S |
| Dépendances | F01 |

### F03 — Module demandes (pipeline)

| Étape | Détail |
|---|---|
| Spécification | CRUD demandes (table `demandes`), pipeline visuel (reçue → qualifiée → devis_envoyye → acceptee → refusee), lié à un client. Écran `/demandes` avec glisser-déposer de statut |
| Implémentation | Routes `/demandes`, PATCH statut, drag & drop JS |
| Cas de tests | 1. Créer demande liée à un client existant 2. Changer statut → persistance OK 3. Filtrer par canal (formulaire/instagram/whatsapp) 4. Demande sans client → erreur |
| Validation | Cécile rejoue 3 demandes réelles dans le pipeline |
| Priorité | S (fiche C) |
| Dépendances | F02 |

### F04 — Module factures + génération écritures automatiques

| Étape | Détail |
|---|---|
| Spécification | CRUD factures (table `factures`), numérotation séquentielle `FAAAA-NNN`, endpoint `PATCH /factures/{id}/payer` qui génère automatiquement les écritures (débit banque / crédit produit) dans la table `ecritures` |
| Implémentation | Service compta (CdC A.8 séquence 2), génération auto écritures, écran `/factures` |
| Cas de tests | 1. Créer facture acompte → écriture générée 2. Marquer payée → statut MAJ + date_paiement 3. Numérotation sans trou 4. Double paiement → erreur 5. Calcul solde banque OK |
| Validation | Cécile teste avec 3 factures réelles (acompte, solde, carte cadeau) — CdC critère recette Phase 1 |
| Priorité | S (fiche D) |
| Dépendances | F02 |

### F05 — Module comptabilité : calcul URSSAF + charges

| Étape | Détail |
|---|---|
| Spécification | Endpoint `GET /compta/urssaf?trimestre=AAAA-Tn` calculant le montant à déclarer depuis les écritures. Calcul auto des charges à mettre de côté. Écran `/compta` avec écritures filtrables + export CSV |
| Implémentation | `compta_service.py` (CdC A.6), calculs fiscaux micro-entreprise |
| Cas de tests | 1. Calcul URSSAF sur un trimestre passé → comparaison avec calcul manuel Cécile 2. Export CSV → fichier valide 3. Filtre par catégorie → OK 4. Trimestre sans données → montant 0 |
| Validation | Cécile compare avec son calcul manuel sur T3 2026 — CdC critère recette Phase 1 |
| Priorité | C (fiches H, D) |
| Dépendances | F04 |

### F06 — Module KPI : tableau de bord

| Étape | Détail |
|---|---|
| Spécification | Table `kpis` alimentée auto à chaque facture/demande. Endpoint `GET /kpi/dashboard?periode=AAAA-MM`. Écran `/kpi` avec graphiques (CA mensuel, nb demandes, taux conversion, comparaison année précédente) |
| Implémentation | `kpi_service.py`, graphiques (Chart.js côté client) |
| Cas de tests | 1. CA du mois calculé depuis factures payées 2. Taux conversion = demandes acceptées / demandes reçues 3. Comparaison N vs N-1 OK 4. Période sans données → graphiques vides propres |
| Validation | Cécile vérifie les chiffres vs son Excel actuel |
| Priorité | C (fiche K) |
| Dépendances | F03, F04 |

---

## 🔨 Phase 2 — Hub + agent IA (F07–F12)

### F07 — Déploiement Activepieces + connexion MCP

| Étape | Détail |
|---|---|
| Spécification | Activepieces auto-hébergé (Docker, licence MIT) sur le serveur. Connexion MCP Fotostudio + site WordPress. Variables d'environnement sécurisées |
| Implémentation | `hub/docker-compose.yml`, config Activepieces, test connexion MCP |
| Cas de tests | 1. Activepieces accessible en HTTPS 2. Connecteur MCP Fotostudio répond 3. Connecteur MCP WordPress répond 4. Mauvais token → erreur propre |
| Validation | Cécile ouvre l'interface Activepieces et voit les connecteurs actifs |
| Priorité | S — bloquant Phase 2 |
| Dépendances | F01 |

### F08 — Agent IA interchangeable (couche d'abstraction)

| Étape | Détail |
|---|---|
| Spécification | Agent IA branché via MCP / API compatible OpenAI. Config dans `agent-ia/config.yaml`. Prompts versionnés dans `agent-ia/prompts/`. Test de changement de fournisseur (Claude → Mistral) sans toucher au code |
| Implémentation | Couche d'abstraction (LiteLLM ou équivalent), chargement dynamique du fournisseur |
| Cas de tests | 1. Appel IA avec Claude → réponse OK 2. Changer config.yaml → Mistral → réponse OK 3. Même prompt, même format de sortie 4. Fournisseur indisponible → fallback ou erreur propre |
| Validation | CdC critère recette Phase 2 : changement de fournisseur = changement de config uniquement |
| Priorité | S (exigence transverse) |
| Dépendances | F07 |

### F09 — Flow F1 : demande site → Fotostudio → KPI automatique

| Étape | Détail |
|---|---|
| Spécification | Flow Activepieces F1 (CdC A.4). Webhook site → créer/MAJ client → créer demande → agent IA génère brouillon réponse → brouillon dans Fotostudio |
| Implémentation | Flow F1 dans Activepieces, appel API cœur métier, prompt `demande-reponse.md` |
| Cas de tests | 1. Envoyer 5 demandes fictives via formulaire site 2. Vérifier : client créé, demande statut « reçue », brouillon dans Fotostudio 3. Demande sans email → gérée gracieusement |
| Validation | CdC critère recette Phase 2 : 5 demandes fictives passent de bout en bout sans intervention |
| Priorité | S (fiche C) |
| Dépendances | F03, F07, F08 |

### F10 — Flow F2 : facture Fotostudio → compta automatique

| Étape | Détail |
|---|---|
| Spécification | Flow Activepieces F2 (CdC A.4). Webhook paiement Fotostudio → POST facture cœur → PATCH payer → écritures auto + MAJ KPI |
| Implémentation | Flow F2, séquence CdC A.8 |
| Cas de tests | 1. Simuler 3 paiements Fotostudio (acompte, solde, produit) 2. Vérifier écritures générées dans cœur 3. KPI MAJ 4. Paiement en double → ignoré sans erreur |
| Validation | Cécile vérifie que sa compta se met à jour toute seule |
| Priorité | S (fiche D) |
| Dépendances | F04, F07 |

### F11 — Écran tableau de bord unifié

| Étape | Détail |
|---|---|
| Spécification | Écran `/` du cœur métier affichant : KPI du mois (F06), alertes du jour, prochains RDV Fotostudio, demandes en attente de réponse |
| Implémentation | Template dashboard, appels API internes + MCP Fotostudio pour les RDV |
| Cas de tests | 1. KPI du mois affichés 2. Alertes cliquables → détail 3. Prochains RDV Fotostudio affichés 4. Demandes en attente visibles |
| Validation | Cécile ouvre le dashboard et retrouve toutes ses infos au même endroit |
| Priorité | C (fiche K) |
| Dépendances | F06, F09 |

### F12 — Module œuvres (photographie artistique)

| Étape | Détail |
|---|---|
| Spécification | CRUD œuvres (table `oeuvres`), écran `/oeuvres`. Vente d'œuvre → facture auto (type « oeuvre ») + écriture compta artiste |
| Implémentation | Routes `/oeuvres`, lien avec F04 (facture type œuvre) |
| Cas de tests | 1. Créer œuvre → visible 2. Marquer vendue → facture auto générée 3. Compta artiste MAJ 4. Export liste œuvres |
| Validation | Cécile enregistre une vente d'œuvre fictive |
| Priorité | W (fiche J) |
| Dépendances | F02, F04 |

---

## 🔨 Phase 3 — Tâches planifiées (F13–F16)

### F13 — Flow F3 : planning hebdomadaire auto

| Étape | Détail |
|---|---|
| Spécification | Cron dimanche 20h. Récupère RDV Fotostudio semaine suivante + tâches récurrentes → génère planning → notification Cécile (appli + mail). Écran `/planning` avec tâches cochables |
| Implémentation | Flow F3 + écran planning |
| Cas de tests | 1. 4 dimanches consécutifs → planning généré 2. RDV Fotostudio bien importés 3. Tâches récurrentes présentes 4. Cocher une tâche → persisté |
| Validation | CdC critère recette Phase 3 : 4 semaines consécutives OK |
| Priorité | C (fiche L) |
| Dépendances | F07, F11 |

### F14 — Flow F5 : alertes RDV (iPhone < 1h)

| Étape | Détail |
|---|---|
| Spécification | Cron toutes les 15 min. Cherche RDV < 1h → push notification iPhone Cécile |
| Implémentation | Flow F5, intégration push (Pushover ou équivalent) |
| Cas de tests | 1. RDV dans 30 min → notif reçue 2. RDV dans 2h → pas de notif 3. Notif reçue une seule fois par RDV |
| Validation | Cécile teste avec un RDV fictif dans 30 min |
| Priorité | C (fiche L) |
| Dépendances | F07, F11 |

### F15 — Flow F4 : relance 1 an bébé (fidélisation)

| Étape | Détail |
|---|---|
| Spécification | Cron quotidien 9h. Cherche clients avec date_naissance = aujourd'hui - 1 an → agent IA (prompt `relance-1an.md`) → mail personnalisé envoyé via Fotostudio/Gmail |
| Implémentation | Flow F4, prompt versionné |
| Cas de tests | 1. 2 familles fictives avec date_naissance = -1 an 2. Mail reçu avec prénom et civilité personnalisés 3. Offre tirage dans les 3 mois présente 4. Famille sans date_naissance → ignorée |
| Validation | CdC critère recette Phase 3 : 2 familles fictives, mails reçus personnalisés |
| Priorité | W (fiche I) |
| Dépendances | F08, F09 |

### F16 — Flows F6 + F7 : récap KPI hebdo + rappel chèque

| Étape | Détail |
|---|---|
| Spécification | F6 : cron lundi 8h, récap KPI + alertes (agent IA, prompt `recap-kpi.md`). F7 : cron quotidien 10h, rappel chèque non déposé > 7 jours |
| Implémentation | Flows F6 et F7 |
| Cas de tests | 1. Lundi 8h → récap reçu avec chiffres du mois 2. Alerte CA en baisse > 20 % → prioritaire 3. Chèque déposé il y a 8 jours → alerte reçue 4. Chèque déposé il y a 2 jours → pas d'alerte |
| Validation | Cécile reçoit le récap du lundi et valide le format |
| Priorité | C (fiche K) / S (fiche D) |
| Dépendances | F06, F10, F08 |

---

## 🔨 Phase 4 — Rodage (F17)

### F17 — Recette globale + ajustements

| Étape | Détail |
|---|---|
| Spécification | 4 semaines de recette globale. Checklist de non-régression (Fotostudio, site inchangés). Ajustements suite aux retours Cécile. Mise à jour documentation livrable (manuel utilisateur, doc technique, cahier de recette signé) |
| Implémentation | Corrections de bugs, optimisations, finalisation docs |
| Cas de tests | 1. Checklist non-régression : 10 points (Fotostudio OK, site OK, mails OK…) 2. Tous les cas de tests F01–F16 rejoués et passés 3. Temps de réponse API < 500 ms 4. Dashboard se charge < 2 s |
| Validation | CdC critère recette Phase 4 : checklist signée par Cécile, cahier de recette archivé |
| Priorité | S — clôture du projet |
| Dépendances | F01–F16 |

---

## 📊 Matrice de dépendances

```mermaid
flowchart TB
    F01 --> F02 --> F03 --> F06
    F01 --> F04 --> F05
    F04 --> F06
    F01 --> F07 --> F08 --> F09
    F03 --> F09
    F04 --> F10
    F07 --> F10
    F06 --> F11 --> F13
    F07 --> F13
    F08 --> F15
    F09 --> F15
    F06 --> F16
    F10 --> F16
    F08 --> F16
    F02 --> F12
    F04 --> F12
    F13 --> F14
    F11 --> F14
    F01 --> F17
    F16 --> F17
```

---

## 📋 Checklist pour l'agent IA (à chaque fonctionnalité)

- [ ] `openspec new change FXX-nom` → proposal, design, specs, tasks rédigés
- [ ] `openspec apply change` → implémentation conforme aux tasks
- [ ] Cas de tests rédigés et fournis à Cécile (données de test + résultat attendu)
- [ ] Cécile exécute les tests → tous passés ✅
- [ ] Recette signée par Cécile
- [ ] `openspec archive change FXX-nom`
- [ ] Commit `feat: FXX nom (@FXX)`
- [ ] Passage à la fonctionnalité suivante

---

## 🔗 Références

- [Cahier des charges v20261214T2353](cahier-des-charges.md) —CDC complet + annexe A (détails d'implémentation)
- [Étude technique](etude-technique.md) — pistes et estimations
- [Recueil des cas d'utilisation](fiches-cas-utilisation/index.md) — fiches A–L + transverses
- [Migration C vers B](migration-c-vers-b.md) — feuille de route long terme
- [Glossaire](glossaire.md) — termes techniques
