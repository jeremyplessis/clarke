"""Module clients (F02) : API, validation, recherche, effacement RGPD, écran."""

import sqlite3

import pytest
from fastapi.testclient import TestClient

from app.services.client_service import NOM_ANONYME
from tests.conftest import MOT_DE_PASSE


@pytest.fixture
def api(client_avec_compte: TestClient) -> TestClient:
    jeton = client_avec_compte.post(
        "/api/v1/auth/jeton", data={"username": "cecile", "password": MOT_DE_PASSE}
    ).json()["access_token"]
    client_avec_compte.headers["Authorization"] = f"Bearer {jeton}"
    return client_avec_compte


def _creer(api, **champs):
    reponse = api.post("/api/v1/clients", json={"nom": "Dupont", **champs})
    assert reponse.status_code == 201, reponse.text
    return reponse.json()


# --- API ---------------------------------------------------------------------

def test_api_clients_exige_un_jeton(client_avec_compte):
    assert client_avec_compte.get("/api/v1/clients").status_code == 401


def test_creation_puis_visible_dans_la_liste_et_le_detail(api):
    cree = _creer(api, prenom="Léa", email="lea@example.fr", type="particulier", source="site")
    assert cree["id"] and cree["source"] == "site"
    liste = api.get("/api/v1/clients").json()
    assert liste["total"] == 1 and liste["elements"][0]["prenom"] == "Léa"
    detail = api.get(f"/api/v1/clients/{cree['id']}").json()
    assert detail["email"] == "lea@example.fr"
    assert detail["demandes"] == [] and detail["seances"] == [] and detail["factures"] == []


@pytest.mark.parametrize("email", ["lea.example.fr", "lea@", "@example.fr"])
def test_email_invalide_refuse_422(api, email):
    reponse = api.post("/api/v1/clients", json={"nom": "Dupont", "email": email})
    assert reponse.status_code == 422
    assert "email" in reponse.text
    assert api.get("/api/v1/clients").json()["total"] == 0


@pytest.mark.parametrize("champ, valeur", [("type", "entreprise"), ("source", "facebook")])
def test_valeur_non_autorisee_refusee_422(api, champ, valeur):
    assert api.post("/api/v1/clients", json={"nom": "Dupont", champ: valeur}).status_code == 422


def test_nom_obligatoire(api):
    assert api.post("/api/v1/clients", json={"prenom": "Léa"}).status_code == 422
    assert api.post("/api/v1/clients", json={"nom": "  "}).status_code == 422


def test_client_inexistant_404(api):
    assert api.get("/api/v1/clients/999").status_code == 404
    assert api.patch("/api/v1/clients/999", json={"telephone": "06"}).status_code == 404
    assert api.delete("/api/v1/clients/999").status_code == 404


def test_modification_persistee(api):
    cree = _creer(api, telephone="06 00 00 00 00")
    reponse = api.patch(f"/api/v1/clients/{cree['id']}", json={"telephone": "06 11 22 33 44"})
    assert reponse.status_code == 200
    detail = api.get(f"/api/v1/clients/{cree['id']}").json()
    assert detail["telephone"] == "06 11 22 33 44"
    assert detail["nom"] == "Dupont"  # champ non fourni : inchangé


def test_modification_email_invalide_refusee(api):
    cree = _creer(api, email="ok@example.fr")
    assert api.patch(f"/api/v1/clients/{cree['id']}", json={"email": "pas-un-mail"}).status_code == 422
    assert api.get(f"/api/v1/clients/{cree['id']}").json()["email"] == "ok@example.fr"


def test_recherche_par_nom_insensible_a_la_casse(api):
    _creer(api, nom="Martin")
    _creer(api, nom="Martinez")
    _creer(api, nom="Bernard", prenom="Marta")
    _creer(api, nom="Durand")
    noms = [c["nom"] for c in api.get("/api/v1/clients", params={"q": "MART"}).json()["elements"]]
    assert sorted(noms) == ["Bernard", "Martin", "Martinez"]  # Bernard : prénom Marta


def test_filtres_type_et_source_combines(api):
    _creer(api, nom="A", type="particulier", source="site")
    _creer(api, nom="B", type="particulier", source="instagram")
    _creer(api, nom="C", type="galerie", source="site")
    resultat = api.get("/api/v1/clients", params={"type": "particulier", "source": "site"}).json()
    assert [c["nom"] for c in resultat["elements"]] == ["A"]
    assert api.get("/api/v1/clients", params={"source": "site"}).json()["total"] == 2


def test_pagination(api):
    for i in range(30):
        _creer(api, nom=f"Client {i:02d}")
    page1 = api.get("/api/v1/clients", params={"par_page": 25}).json()
    page2 = api.get("/api/v1/clients", params={"par_page": 25, "page": 2}).json()
    assert page1["total"] == 30 and page1["pages"] == 2
    assert len(page1["elements"]) == 25 and len(page2["elements"]) == 5


def test_suppression_sans_donnees_rattachees(api):
    cree = _creer(api)
    assert api.delete(f"/api/v1/clients/{cree['id']}").status_code == 204
    assert api.get(f"/api/v1/clients/{cree['id']}").status_code == 404
    assert api.get("/api/v1/clients").json()["total"] == 0


def test_effacement_rgpd_avec_facture_et_ecritures(api, reglages):
    cree = _creer(api, nom="Lambert", email="lambert@example.fr")
    connexion = sqlite3.connect(reglages.chemin_base)
    connexion.execute("PRAGMA foreign_keys = ON")
    connexion.execute(
        "INSERT INTO demandes (client_id, canal, date_demande, contenu_message) VALUES (?, 'formulaire', '2027-01-03', 'Bonjour, je suis Mme Lambert')",
        (cree["id"],),
    )
    facture_id = connexion.execute(
        "INSERT INTO factures (client_id, numero, type, date_emission, montant_ttc) VALUES (?, 'F2027-001', 'acompte', '2027-01-05', 10000)",
        (cree["id"],),
    ).lastrowid
    compte_id = connexion.execute("INSERT INTO comptes (code, libelle, type) VALUES ('512', 'Banque', 'banque')").lastrowid
    connexion.execute(
        "INSERT INTO ecritures (facture_id, compte_id, date, libelle, debit, categorie) VALUES (?, ?, '2027-01-05', 'Acompte', 10000, 'banque')",
        (facture_id, compte_id),
    )
    connexion.commit()

    assert api.delete(f"/api/v1/clients/{cree['id']}").status_code == 204
    assert api.get(f"/api/v1/clients/{cree['id']}").status_code == 404

    assert connexion.execute("SELECT count(*) FROM clients WHERE email = 'lambert@example.fr'").fetchone()[0] == 0
    assert connexion.execute("SELECT contenu_message FROM demandes").fetchone()[0] is None
    nom_facture = connexion.execute(
        "SELECT c.nom, f.montant_ttc FROM factures f JOIN clients c ON c.id = f.client_id"
    ).fetchone()
    assert nom_facture == (NOM_ANONYME, 10000)
    assert connexion.execute("SELECT debit FROM ecritures").fetchone()[0] == 10000
    # la fiche anonyme n'apparaît pas dans la liste
    assert api.get("/api/v1/clients").json()["total"] == 0


# --- Écran /clients ----------------------------------------------------------

@pytest.fixture
def ecran(client_avec_compte: TestClient) -> TestClient:
    client_avec_compte.post("/connexion", data={"mot_de_passe": MOT_DE_PASSE})
    return client_avec_compte


def test_ecran_exige_la_connexion(client_avec_compte):
    assert client_avec_compte.get("/clients", follow_redirects=False).headers["location"] == "/connexion"


def test_ecran_creation_modification_suppression(ecran):
    reponse = ecran.post("/clients/nouveau", data={"nom": "Moreau", "prenom": "Inès", "email": "ines@example.fr", "type": "particulier", "source": "instagram"})
    assert "Client créé" in reponse.text and "Moreau Inès" in reponse.text
    liste = ecran.get("/clients").text
    assert "Moreau Inès" in liste and "Instagram" in liste
    client_id = int(str(reponse.url).split("/clients/")[1].split("?")[0])

    reponse = ecran.post(f"/clients/{client_id}/modifier", data={"nom": "Moreau", "prenom": "Inès", "email": "ines@example.fr", "telephone": "06 12 34 56 78", "type": "particulier", "source": "instagram"})
    assert "Modifications enregistrées" in reponse.text and "06 12 34 56 78" in reponse.text

    confirmation = ecran.get(f"/clients/{client_id}/supprimer").text
    assert "définitif" in confirmation
    reponse = ecran.post(f"/clients/{client_id}/supprimer")
    assert "Le client a été effacé" in reponse.text and "Moreau Inès" not in reponse.text


def test_ecran_email_invalide_affiche_l_erreur_sans_creer(ecran):
    reponse = ecran.post("/clients/nouveau", data={"nom": "Petit", "email": "petit.example.fr", "type": "particulier"})
    assert reponse.status_code == 422
    assert "pas l&#39;air valide" in reponse.text or "pas l'air valide" in reponse.text
    assert "Pas encore de client" in ecran.get("/clients").text


def test_ecran_recherche_et_filtres(ecran):
    for nom, source in [("Garcia", "site"), ("Roux", "instagram"), ("Garnier", "instagram")]:
        ecran.post("/clients/nouveau", data={"nom": nom, "type": "particulier", "source": source})
    page = ecran.get("/clients", params={"q": "gar"}).text
    assert "Garcia" in page and "Garnier" in page and "Roux" not in page
    page = ecran.get("/clients", params={"q": "gar", "source": "instagram"}).text
    assert "Garnier" in page and "Garcia" not in page
    assert "Aucun client ne correspond" in ecran.get("/clients", params={"q": "zzz"}).text


def test_ecran_modifier_vider_le_nom_refuse(ecran):
    reponse = ecran.post("/clients/nouveau", data={"nom": "Blanc", "type": "particulier"})
    client_id = int(str(reponse.url).split("/clients/")[1].split("?")[0])
    reponse = ecran.post(f"/clients/{client_id}/modifier", data={"nom": "", "type": "particulier"})
    assert reponse.status_code == 422 and "Le nom est obligatoire" in reponse.text
