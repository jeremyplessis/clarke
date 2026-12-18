# 🔌 L'API de Clarke

> Pour les personnes (ou les automatisations) qui parlent à Clarke sans passer par l'écran : le hub Activepieces, un script… Cécile n'a pas besoin de lire cette page 😉.
> 📖 Un mot qui coince ? Direction le [glossaire](../glossaire.md).

Toutes les adresses commencent par `/api/v1` (en production : `https://clarke.cecileplessis.com/api/v1`). La documentation interactive est disponible sur `/api/docs`.

```mermaid
sequenceDiagram
    participant Hub as ⚙️ Hub / script
    participant Clarke as 🏢 Clarke
    Hub->>Clarke: POST /api/v1/auth/jeton (identifiant + mot de passe)
    Clarke-->>Hub: jeton JWT (valable 12 h)
    Hub->>Clarke: GET /api/v1/clients<br/>Authorization: Bearer <jeton>
    Clarke-->>Hub: liste des clients
```

## 🩺 Santé

```bash
curl http://127.0.0.1:8420/health
# {"status":"ok","version":"v20261217T1631"}
```

## 🔑 Obtenir un jeton

```bash
JETON=$(curl -s -d "username=cecile&password=<mot de passe>" http://127.0.0.1:8420/api/v1/auth/jeton \
        | python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
curl -H "Authorization: Bearer $JETON" http://127.0.0.1:8420/api/v1/moi
# {"identifiant":"cecile"}
```

Sans jeton, avec un jeton faux ou expiré : réponse `401`.

## 👥 Clients (F02)

| Méthode | Adresse | Rôle | Réponses |
|---|---|---|---|
| `GET` | `/clients?q=&type=&source=&page=&par_page=` | Liste paginée (25 par page), recherche nom/prénom, filtres combinables | `200` |
| `POST` | `/clients` | Créer un client | `201`, `422` |
| `GET` | `/clients/{id}` | Fiche + historique (demandes, séances, factures) | `200`, `404` |
| `PATCH` | `/clients/{id}` | Modifier (seuls les champs envoyés changent) | `200`, `404`, `422` |
| `DELETE` | `/clients/{id}` | Effacement RGPD | `204`, `404` |

Valeurs autorisées : `type` ∈ `particulier`, `galerie`, `collectivite` · `source` ∈ `site`, `instagram`, `whatsapp`, `bouche-a-oreille` · `date_naissance` au format `AAAA-MM-JJ`.

```bash
# Créer
curl -s -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"nom":"Garcia","prenom":"Emma","email":"emma@example.fr","source":"site"}' \
     http://127.0.0.1:8420/api/v1/clients
# {"id":1,"nom":"Garcia","prenom":"Emma","email":"emma@example.fr","telephone":null,"type":"particulier","source":"site",...}

# Rechercher « gar » parmi les clients venus du site
curl -s -H "Authorization: Bearer $JETON" "http://127.0.0.1:8420/api/v1/clients?q=gar&source=site"
# {"elements":[{...}],"total":1,"page":1,"pages":1,"par_page":25}

# Modifier le téléphone
curl -s -X PATCH -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"telephone":"06 12 34 56 78"}' http://127.0.0.1:8420/api/v1/clients/1

# E-mail invalide → 422, le champ en cause est indiqué
curl -s -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"nom":"Test","email":"pas-un-mail"}' http://127.0.0.1:8420/api/v1/clients
# {"detail":[{"type":"value_error","loc":["body","email"],...}]}

# Effacer (RGPD)
curl -s -X DELETE -H "Authorization: Bearer $JETON" http://127.0.0.1:8420/api/v1/clients/1   # 204
```

<details>
<summary>🔎 Pour les curieux · ce que fait exactement l'effacement RGPD</summary>

- La fiche du client est supprimée : elle disparaît de la liste et son adresse répond `404`.
- Ses **demandes** et **séances** sont rattachées à une fiche technique anonyme « Client effacé (RGPD) », sans contenu de message ni lieu.
- Ses **factures** sont rattachées à cette même fiche, avec leurs montants : les **écritures comptables restent intactes** (obligation légale de conservation pendant 10 ans).
- Les **œuvres** qu'il avait achetées perdent simplement leur acheteur.
- La fiche anonyme n'apparaît jamais dans la liste des clients.

</details>

## 📥 Demandes (F03)

| Méthode | Adresse | Rôle | Réponses |
|---|---|---|---|
| `GET` | `/demandes?canal=&type_seance=&statut=&client_id=&page=&par_page=` | Liste paginée (50 par page), plus récentes d'abord, filtres combinables | `200`, `422` |
| `POST` | `/demandes` | Créer une demande (statut initial `recue`) | `201`, `409`, `422` |
| `GET` | `/demandes/{id}` | Détail d'une demande | `200`, `404` |
| `PATCH` | `/demandes/{id}` | Modifier (statut, réponse, dates…) ; seuls les champs envoyés changent | `200`, `404`, `409`, `422` |
| `DELETE` | `/demandes/{id}` | Supprimer | `204`, `404` |

Valeurs autorisées : `canal` ∈ `formulaire`, `instagram`, `whatsapp`, `telephone` · `type_seance` ∈ `famille`, `naissance`, `grossesse`, `mariage`, `identite`, `oeuvre` · `statut` ∈ `recue`, `qualifiee`, `devis_envoye`, `acceptee`, `refusee` (ordre libre) · dates `AAAA-MM-JJ` ou `AAAA-MM-JJTHH:MM:SS`.

Règles :
- `client_id` est **obligatoire** et doit désigner un client existant, sinon `422`.
- `date_demande` absente → horodatage du serveur.
- Passage à `devis_envoye` sans `date_reponse` → `date_reponse` horodatée par le serveur.
- **Anti-doublon** (pour le hub, flow F09) : une demande identique (même client, canal, `date_demande` et message) répond `409` avec l'identifiant de la demande existante, sans rien créer. Un webhook rejoué est donc sans danger : il suffit de traiter `409` comme un succès.

```bash
# Créer une demande venue du formulaire du site
curl -s -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"client_id":1,"canal":"formulaire","type_seance":"naissance","date_demande":"2026-12-18T09:30:00","contenu_message":"Bonjour, bébé prévu en mars"}' \
     http://127.0.0.1:8420/api/v1/demandes
# {"id":1,"client_id":1,"client_nom":"Emma Garcia","canal":"formulaire","type_seance":"naissance","statut":"recue",...}

# Même appel rejoué → 409
# {"detail":"Cette demande est déjà enregistrée.","demande_id":1}

# Faire avancer dans le pipeline
curl -s -X PATCH -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"statut":"devis_envoye"}' http://127.0.0.1:8420/api/v1/demandes/1
# {...,"statut":"devis_envoye","date_reponse":"2026-12-18T09:45:12",...}

# Les demandes Instagram de type mariage
curl -s -H "Authorization: Bearer $JETON" "http://127.0.0.1:8420/api/v1/demandes?canal=instagram&type_seance=mariage"

# Client inexistant → 422
curl -s -H "Authorization: Bearer $JETON" -H "Content-Type: application/json" \
     -d '{"client_id":999,"canal":"formulaire"}' http://127.0.0.1:8420/api/v1/demandes
# {"detail":[{"loc":["body","client_id"],"msg":"Le client indiqué n'existe pas.","type":"client_inexistant"}]}
```

<details>
<summary>🔎 Pour les curieux · l'écran pipeline</summary>

- L'écran `/demandes` (connexion par cookie) range les demandes en 5 colonnes, une par statut.
- Le glisser-déposer appelle `POST /demandes/{id}/statut` en JSON (`{"statut": "..."}`) ; si le serveur refuse, la carte revient à sa place et un message s'affiche.
- Sur iPhone, des boutons ◀ ▶ envoient le même changement par formulaire classique.
- Les demandes acceptées ou refusées depuis plus de 6 mois sont masquées par défaut (`?tout=1` pour les voir).
- L'unicité est aussi garantie par la base : index unique `ux_demandes_metier` (migration `0002_demandes_unicite.sql`).

</details>

