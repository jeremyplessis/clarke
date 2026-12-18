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
