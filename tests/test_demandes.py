"""Module demandes (F03) : API, pipeline, filtres, anti-doublon, écran."""

import re
import sqlite3
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from tests.conftest import MOT_DE_PASSE


@pytest.fixture
def api(client_avec_compte: TestClient) -> TestClient:
    jeton = client_avec_compte.post(
        "/api/v1/auth/jeton", data={"username": "cecile", "password": MOT_DE_PASSE}
    ).json()["access_token"]
    client_avec_compte.headers["Authorization"] = f"Bearer {jeton}"
    return client_avec_compte


def _client(api, nom="Garcia", prenom="Emma") -> int:
    return api.post("/api/v1/clients", json={"nom": nom, "prenom": prenom}).json()["id"]


def _demande(api, client_id, **champs):
    reponse = api.post("/api/v1/demandes", json={"client_id": client_id, "canal": "formulaire", **champs})
    assert reponse.status_code == 201, reponse.text
    return reponse.json()


# --- Enregistrement ------------------------------------------------------------

def test_api_demandes_exige_un_jeton(client_avec_compte):
    assert client_avec_compte.get("/api/v1/demandes").status_code == 401
    assert client_avec_compte.post("/api/v1/demandes", json={}).status_code == 401


def test_demande_liee_a_un_client_creee_en_statut_recue(api):
    client_id = _client(api)
    cree = _demande(api, client_id, type_seance="naissance", contenu_message="Bonjour, bébé prévu en mars")
    assert cree["statut"] == "recue"
    assert cree["client_nom"] == "Emma Garcia"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", cree["date_demande"])
    assert api.get(f"/api/v1/demandes/{cree['id']}").json()["contenu_message"].startswith("Bonjour")
    assert api.get(f"/api/v1/clients/{client_id}").json()["demandes"][0]["id"] == cree["id"]


def test_date_demande_fournie_par_le_hub_est_conservee(api):
    cree = _demande(api, _client(api), date_demande="2026-12-01T10:15:00")
    assert cree["date_demande"] == "2026-12-01T10:15:00"


@pytest.mark.parametrize("corps", [
    {"canal": "formulaire"},                      # sans client
    {"client_id": 9999, "canal": "formulaire"},   # client inexistant
])
def test_demande_sans_client_valide_rejetee(api, corps):
    reponse = api.post("/api/v1/demandes", json=corps)
    assert reponse.status_code == 422
    assert api.get("/api/v1/demandes").json()["total"] == 0


@pytest.mark.parametrize("champ, valeur", [("canal", "facebook"), ("type_seance", "boudoir"), ("statut", "perdue")])
def test_valeur_hors_liste_rejetee(api, champ, valeur):
    corps = {"client_id": _client(api), "canal": "formulaire", champ: valeur}
    assert api.post("/api/v1/demandes", json=corps).status_code == 422
    assert api.get("/api/v1/demandes").json()["total"] == 0


def test_doublon_rejete_sans_creer_de_seconde_demande(api):
    client_id = _client(api)
    corps = {"client_id": client_id, "canal": "formulaire", "date_demande": "2026-12-10T08:00:00",
             "contenu_message": "Séance famille ?"}
    premiere = api.post("/api/v1/demandes", json=corps)
    seconde = api.post("/api/v1/demandes", json=corps)
    assert premiere.status_code == 201
    assert seconde.status_code == 409 and seconde.json()["demande_id"] == premiere.json()["id"]
    assert api.get("/api/v1/demandes").json()["total"] == 1
    # Un message différent n'est pas un doublon.
    assert api.post("/api/v1/demandes", json={**corps, "contenu_message": "Autre"}).status_code == 201


def test_unicite_garantie_aussi_par_la_base(api, reglages):
    _demande(api, _client(api), date_demande="2026-12-10T08:00:00")
    connexion = sqlite3.connect(reglages.chemin_base)
    with pytest.raises(sqlite3.IntegrityError):
        connexion.execute("INSERT INTO demandes (client_id, canal, date_demande) VALUES (1, 'formulaire', '2026-12-10T08:00:00')")


# --- Changement de statut ----------------------------------------------------------

def test_changement_de_statut_persiste(api):
    cree = _demande(api, _client(api))
    assert api.patch(f"/api/v1/demandes/{cree['id']}", json={"statut": "qualifiee"}).json()["statut"] == "qualifiee"
    assert api.get(f"/api/v1/demandes/{cree['id']}").json()["statut"] == "qualifiee"
    # Ordre libre : de « qualifiée » directement à « refusée ».
    assert api.patch(f"/api/v1/demandes/{cree['id']}", json={"statut": "refusee"}).json()["statut"] == "refusee"


def test_statut_invalide_rejete_sans_modification(api):
    cree = _demande(api, _client(api))
    assert api.patch(f"/api/v1/demandes/{cree['id']}", json={"statut": "gagnee"}).status_code == 422
    assert api.get(f"/api/v1/demandes/{cree['id']}").json()["statut"] == "recue"


def test_date_reponse_horodatee_au_passage_a_devis_envoye(api):
    cree = _demande(api, _client(api))
    assert cree["date_reponse"] is None
    modifiee = api.patch(f"/api/v1/demandes/{cree['id']}", json={"statut": "devis_envoye"}).json()
    assert modifiee["date_reponse"].startswith(date.today().isoformat())
    # Une date fournie explicitement est respectée.
    autre = _demande(api, _client(api, "Roux", "Paul"))
    modifiee = api.patch(f"/api/v1/demandes/{autre['id']}",
                         json={"statut": "devis_envoye", "date_reponse": "2026-12-05"}).json()
    assert modifiee["date_reponse"] == "2026-12-05"


def test_modification_et_suppression(api):
    cree = _demande(api, _client(api))
    modifiee = api.patch(f"/api/v1/demandes/{cree['id']}",
                         json={"reponse_envoyee": "Merci pour ton message !", "type_seance": "famille"}).json()
    assert modifiee["reponse_envoyee"] == "Merci pour ton message !" and modifiee["type_seance"] == "famille"
    assert api.patch(f"/api/v1/demandes/{cree['id']}", json={"client_id": 999}).status_code == 422
    assert api.patch("/api/v1/demandes/999", json={"statut": "qualifiee"}).status_code == 404
    assert api.delete(f"/api/v1/demandes/{cree['id']}").status_code == 204
    assert api.get(f"/api/v1/demandes/{cree['id']}").status_code == 404


# --- Filtres -------------------------------------------------------------------------

def test_filtres_par_canal_type_et_statut(api):
    a, b = _client(api), _client(api, "Garnier", "Lucas")
    _demande(api, a, canal="instagram", type_seance="famille")
    _demande(api, a, canal="formulaire", type_seance="famille")
    _demande(api, b, canal="instagram", type_seance="mariage")
    d = _demande(api, b, canal="whatsapp", type_seance="mariage")
    api.patch(f"/api/v1/demandes/{d['id']}", json={"statut": "acceptee"})

    def total(**params):
        return api.get("/api/v1/demandes", params=params).json()["total"]

    assert total(canal="instagram") == 2
    assert total(canal="instagram", type_seance="mariage") == 1
    assert total(statut="acceptee") == 1
    assert total(client_id=a) == 2
    assert api.get("/api/v1/demandes", params={"canal": "fax"}).status_code == 422


# --- Écran /demandes ---------------------------------------------------------------

@pytest.fixture
def ecran(api: TestClient) -> TestClient:
    api.post("/connexion", data={"mot_de_passe": MOT_DE_PASSE})
    return api


def _colonne(html: str, statut: str) -> str:
    debut = html.index(f'<section class="colonne" data-statut="{statut}"')
    return html[debut:html.index("</section>", debut)]


def test_ecran_exige_la_connexion(client_avec_compte):
    assert client_avec_compte.get("/demandes", follow_redirects=False).headers["location"] == "/connexion"
    reponse = client_avec_compte.post("/demandes/1/statut", json={"statut": "qualifiee"})
    assert reponse.status_code == 401


def test_ecran_creation_puis_carte_dans_la_colonne_recue(ecran):
    client_id = _client(ecran, "Roux", "Paul")
    formulaire = ecran.get(f"/demandes/nouvelle?client_id={client_id}").text
    assert f'<option value="{client_id}" selected>Roux Paul</option>' in formulaire
    reponse = ecran.post("/demandes/nouvelle", data={
        "client_id": str(client_id), "canal": "telephone", "type_seance": "grossesse",
        "statut": "recue", "date_demande": "2026-12-15", "contenu_message": "Appel pour une séance grossesse",
    })
    assert "Demande créée" in reponse.text and "Téléphone" in reponse.text and "15/12/2026" in reponse.text
    assert "Paul Roux" in _colonne(ecran.get("/demandes").text, "recue")


def test_ecran_demande_sans_client_refusee(ecran):
    reponse = ecran.post("/demandes/nouvelle", data={"client_id": "", "canal": "formulaire", "date_demande": "2026-12-15"})
    assert reponse.status_code == 422 and "Choisis la cliente ou le client" in reponse.text
    assert ecran.get("/api/v1/demandes").json()["total"] == 0


def test_glisser_deposer_persiste_le_statut(ecran):
    cree = _demande(ecran, _client(ecran))
    reponse = ecran.post(f"/demandes/{cree['id']}/statut", json={"statut": "devis_envoye"})
    assert reponse.status_code == 200 and reponse.json()["libelle"] == "Devis envoyé"
    page = ecran.get("/demandes").text  # « après rechargement »
    assert "Emma Garcia" in _colonne(page, "devis_envoye") and "Emma Garcia" not in _colonne(page, "recue")


def test_glisser_deposer_refuse_une_etape_inconnue(ecran):
    cree = _demande(ecran, _client(ecran))
    reponse = ecran.post(f"/demandes/{cree['id']}/statut", json={"statut": "perdue"})
    assert reponse.status_code == 422 and "n'existe pas" in reponse.json()["detail"]
    assert ecran.get(f"/api/v1/demandes/{cree['id']}").json()["statut"] == "recue"


def test_fleches_mobile_changent_l_etape(ecran):
    cree = _demande(ecran, _client(ecran))
    page = ecran.get("/demandes").text
    assert 'aria-label="Avancer vers Qualifiée"' in page
    reponse = ecran.post(f"/demandes/{cree['id']}/statut",
                         data={"statut": "qualifiee", "retour": "/demandes?canal=formulaire"}, follow_redirects=False)
    assert reponse.status_code == 303 and reponse.headers["location"] == "/demandes?canal=formulaire"
    assert ecran.get(f"/api/v1/demandes/{cree['id']}").json()["statut"] == "qualifiee"
    # Un retour vers un autre site est ignoré.
    reponse = ecran.post(f"/demandes/{cree['id']}/statut",
                         data={"statut": "recue", "retour": "https://exemple.org"}, follow_redirects=False)
    assert reponse.headers["location"] == "/demandes"


def test_filtre_du_pipeline_par_canal(ecran):
    a, b = _client(ecran), _client(ecran, "Garnier", "Lucas")
    _demande(ecran, a, canal="instagram")
    _demande(ecran, b, canal="formulaire")
    page = ecran.get("/demandes?canal=instagram").text
    assert "Emma Garcia" in page and "Lucas Garnier" not in page
    page = ecran.get("/demandes?canal=instagram&type_seance=mariage").text
    assert "Emma Garcia" not in page


def test_demandes_closes_anciennes_masquees_par_defaut(ecran):
    vieille = (date.today() - timedelta(days=400)).isoformat()
    cree = _demande(ecran, _client(ecran), date_demande=vieille)
    ecran.patch(f"/api/v1/demandes/{cree['id']}", json={"statut": "refusee"})
    _demande(ecran, _client(ecran, "Garnier", "Lucas"), date_demande=vieille)  # encore ouverte : visible
    page = ecran.get("/demandes").text
    assert "Emma Garcia" not in page and "Lucas Garnier" in page and "1 demande acceptée ou refusée" in page
    assert "Emma Garcia" in ecran.get("/demandes?tout=1").text


def test_ecran_modification_et_suppression(ecran):
    cree = _demande(ecran, _client(ecran), date_demande="2026-12-01T10:15:00")
    formulaire = ecran.get(f"/demandes/{cree['id']}/modifier").text
    assert 'value="2026-12-01"' in formulaire
    reponse = ecran.post(f"/demandes/{cree['id']}/modifier", data={
        "client_id": str(cree["client_id"]), "canal": "formulaire", "type_seance": "famille",
        "statut": "qualifiee", "date_demande": "2026-12-01", "contenu_message": "", "date_reponse": "",
        "reponse_envoyee": "Je te rappelle demain",
    })
    assert "Modifications enregistrées" in reponse.text and "Je te rappelle demain" in reponse.text
    # La date au jour près ne fait pas perdre l'heure d'origine.
    assert ecran.get(f"/api/v1/demandes/{cree['id']}").json()["date_demande"] == "2026-12-01T10:15:00"
    assert "définitif" in ecran.get(f"/demandes/{cree['id']}/supprimer").text
    reponse = ecran.post(f"/demandes/{cree['id']}/supprimer")
    assert "La demande a été supprimée" in reponse.text
    assert ecran.get(f"/demandes/{cree['id']}").status_code == 404


def test_effacement_rgpd_d_un_client_garde_ses_demandes_anonymes(ecran):
    client_id = _client(ecran)
    cree = _demande(ecran, client_id, contenu_message="Infos perso")
    ecran.delete(f"/api/v1/clients/{client_id}")
    demande = ecran.get(f"/api/v1/demandes/{cree['id']}").json()
    assert demande["client_nom"] == "Client effacé (RGPD)" and demande["contenu_message"] is None
