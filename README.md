# 🌿 Clarke

L'outil sur mesure de **Cécile Plessis Photographe** : compta, charges, [KPI](documentation/glossaire.md#kpi) et demandes, au même endroit. Il est construit étape par étape (F01 → F17) selon le [cahier des charges](documentation/cahier-des-charges.md) et le [calendrier d'implémentation](documentation/calendrier-implementation.md).

> 📖 Un mot technique qui coince ? Direction le [glossaire](documentation/glossaire.md). Pour l'usage au quotidien : le [manuel utilisateur](documentation/manuel-utilisateur.md).

## 🗺️ Où en est-on ?

| Étape | Contenu | État |
|---|---|---|
| F01 | Socle technique : base de données, connexion sécurisée, sauvegardes | ✅ v20261217T1631 |
| F02 | Module clients : fiches, recherche, filtres, effacement RGPD | ✅ v20261218T0911 |
| F03 | Module demandes : pipeline en colonnes, glisser-déposer, filtres | 🟡 en recette |
| F04 → F17 | Factures, compta, KPI, hub, agent IA… | ⏳ à venir |

## 🚀 Lancer Clarke sur le Mac de Cécile

Double-clic sur **`Clarke.command`** dans le Finder : Clarke se met à jour, démarre, et le navigateur s'ouvre tout seul sur <http://127.0.0.1:8420>. À la toute première visite, Cécile choisit son mot de passe.

```mermaid
flowchart LR
    A["🖱️ Double-clic<br/>Clarke.command"] --> B["🔄 Mise à jour<br/>du code"] --> C["💾 Sauvegarde<br/>si &gt; 24 h"] --> D["🌐 Navigateur ouvert<br/>sur Clarke"]
```

<details>
<summary>🔎 Pour les curieux · développement, tests et commandes utiles</summary>

Prérequis : [uv](https://docs.astral.sh/uv/) (installé automatiquement par `Clarke.command`).

```bash
uv sync --extra dev                 # environnement + dépendances verrouillées (uv.lock)
.venv/bin/python -m pytest          # suite de tests automatisés
.venv/bin/python -m app.main        # lancer Clarke (port 8000 par défaut, CLARKE_PORT pour changer)
.venv/bin/python -m outils.sauvegarde            # une sauvegarde maintenant
.venv/bin/python -m outils.restaurer             # lister les sauvegardes
.venv/bin/python -m outils.restaurer <fichier>   # restaurer (Clarke arrêté)
.venv/bin/python -m outils.generer_html <fichier.md>…   # versions HTML de la doc
```

**Arborescence** (annexe A.6 du cahier des charges) :

| Dossier | Contenu |
|---|---|
| `app/` | application FastAPI : `main.py`, `models.py`, `schemas.py`, `routes/`, `services/`, `templates/`, `static/` |
| `db/` | `schema.sql` (schéma de référence, annexe A.1) et `migrations/` |
| `tests/` | tests automatisés (pytest) |
| `outils/` | sauvegarde, restauration, génération HTML |
| `env/` | modèles de variables par environnement (`*.env.example`) |
| `deploiement/` | `Caddyfile` (HTTPS) |
| `hub/`, `agent-ia/` | hub Activepieces (F07) et agent IA interchangeable (F08) |
| `reprise-kpi/` | code de l'outil KPI d'origine, repris tel quel et fusionné module par module |

**API** : `GET /health` (libre), `POST /api/v1/auth/jeton` (formulaire `username`/`password` → jeton JWT), puis en-tête `Authorization: Bearer <jeton>` sur tous les autres endpoints. Détails et exemples : [documentation de l'API](documentation/technique/api.md) ; documentation interactive : `/api/docs`.

</details>

## 🧪 Les trois environnements

| Environnement | Où | Données |
|---|---|---|
| 🧪 **Dev** | Mac de Cécile, `Clarke.command` (sans Docker) | base `donnees/clarke-dev.sqlite3` |
| 🧪 **Recette** | serveur, `https://recette.cecileplessis.com` | copie anonymisée |
| 🟢 **Prod** | serveur, `https://clarke.cecileplessis.com` | données réelles |

<details>
<summary>🔎 Pour les curieux · déploiement Docker (recette et prod)</summary>

```bash
cp env/recette.env.example env/recette.env     # compléter CLARKE_CLE_SECRETE (longue chaîne aléatoire)
CLARKE_ENV_FICHIER=env/recette.env CLARKE_VERSION=$(git describe --tags) docker compose up -d --build
curl -fs https://recette.cecileplessis.com/health
```

- `clarke` : l'application ; `sauvegarde` : copie chaque nuit à 02:00 ; `proxy` : Caddy, certificat HTTPS automatique et redirection HTTP → HTTPS.
- Secrets : uniquement dans `env/*.env` (jamais versionnés). En recette/prod, Clarke refuse de démarrer sans `CLARKE_CLE_SECRETE`.
- **Rollback** vers la version précédente :

```bash
docker compose down
git checkout v<tag-precedent>
CLARKE_ENV_FICHIER=env/prod.env CLARKE_VERSION=v<tag-precedent> docker compose up -d --build
```

La base (volume `donnees`) n'est pas touchée par un rollback ; si un schéma plus récent a été appliqué, restaurer la sauvegarde d'avant la mise à jour (ci-dessous).

</details>

## 💾 Sauvegardes

- **Quand ?** Chaque nuit à 02:00 sur le serveur ; sur le Mac (éteint la nuit), au démarrage de Clarke si la dernière copie a plus de 24 h ; et à la demande avec le bouton « Sauvegarder maintenant ».
- **Combien de temps ?** Toutes les copies des 30 derniers jours, plus une copie par mois conservée sans limite.
- **Où ?** Dans `donnees/sauvegardes/`, plus une copie externe (disque, NAS…) dès que `CLARKE_RCLONE_DESTINATION` est renseignée.

<details>
<summary>🔎 Pour les curieux · restaurer une sauvegarde</summary>

1. Arrêter Clarke (fermer la fenêtre de `Clarke.command`, ou `docker compose stop clarke`).
2. `python -m outils.restaurer` pour lister les copies, puis `python -m outils.restaurer clarke-AAAAMMJJTHHMMSS.sqlite3`.
3. Relancer Clarke. La base remplacée est conservée à côté (`….avant-restauration-…`), rien n'est perdu.

La copie est faite avec l'API de sauvegarde de SQLite : cohérente même pendant une écriture, sans arrêter le service. Une copie corrompue est refusée (`PRAGMA integrity_check`).

</details>

## 🔒 Sécurité

- Mots de passe : seul un hash **bcrypt** est enregistré.
- Connexion : jeton **JWT** signé, valable 12 h par défaut (`CLARKE_DUREE_JETON_MINUTES`).
- En production : **HTTPS obligatoire**, toute requête HTTP est redirigée.
- [RGPD](documentation/glossaire.md#rgpd) : les données clients restent sur l'infrastructure de Cécile ; droit à l'effacement assuré par le module clients (fiche supprimée, factures conservées sans le nom du client).
