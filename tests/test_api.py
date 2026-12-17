"""Healthcheck, authentification JWT, mots de passe hashés, pages web, HTTPS."""

import sqlite3
from dataclasses import replace
from datetime import UTC, datetime, timedelta

import jwt
from fastapi.testclient import TestClient

from app.main import creer_application
from app.security import ALGORITHME
from tests.conftest import MOT_DE_PASSE


def _jeton(client: TestClient) -> str:
    reponse = client.post("/api/v1/auth/jeton", data={"username": "cecile", "password": MOT_DE_PASSE})
    assert reponse.status_code == 200
    return reponse.json()["access_token"]


def test_health_repond_ok_avec_version(client):
    reponse = client.get("/health")
    assert reponse.status_code == 200
    corps = reponse.json()
    assert corps["status"] == "ok"
    assert corps["version"]


def test_jeton_valide_accepte(client_avec_compte):
    jeton = _jeton(client_avec_compte)
    reponse = client_avec_compte.get("/api/v1/moi", headers={"Authorization": f"Bearer {jeton}"})
    assert reponse.status_code == 200
    assert reponse.json() == {"identifiant": "cecile"}


def test_mauvais_mot_de_passe_refuse(client_avec_compte):
    reponse = client_avec_compte.post("/api/v1/auth/jeton", data={"username": "cecile", "password": "faux"})
    assert reponse.status_code == 401


def test_jeton_absent_refuse(client_avec_compte):
    reponse = client_avec_compte.get("/api/v1/moi")
    assert reponse.status_code == 401
    assert "identifiant" not in reponse.text


def test_jeton_invalide_refuse(client_avec_compte):
    reponse = client_avec_compte.get("/api/v1/moi", headers={"Authorization": "Bearer pas.un.jeton"})
    assert reponse.status_code == 401


def test_jeton_signe_avec_une_autre_cle_refuse(client_avec_compte):
    faux = jwt.encode(
        {"sub": "cecile", "exp": datetime.now(UTC) + timedelta(hours=1)}, "autre-cle-tout-aussi-longue-ok", algorithm=ALGORITHME
    )
    reponse = client_avec_compte.get("/api/v1/moi", headers={"Authorization": f"Bearer {faux}"})
    assert reponse.status_code == 401


def test_jeton_expire_refuse(client_avec_compte, reglages):
    expire = jwt.encode(
        {"sub": "cecile", "exp": datetime.now(UTC) - timedelta(minutes=1)}, reglages.cle_secrete, algorithm=ALGORITHME
    )
    reponse = client_avec_compte.get("/api/v1/moi", headers={"Authorization": f"Bearer {expire}"})
    assert reponse.status_code == 401


def test_mot_de_passe_jamais_stocke_en_clair(client_avec_compte, reglages):
    ligne = sqlite3.connect(reglages.chemin_base).execute(
        "SELECT mot_de_passe_hash FROM utilisateurs"
    ).fetchone()
    assert MOT_DE_PASSE not in ligne[0]
    assert ligne[0].startswith("$2")  # format bcrypt


def test_premiere_visite_redirige_vers_creation_du_mot_de_passe(client):
    reponse = client.get("/", follow_redirects=False)
    assert reponse.headers["location"] == "/premiere-connexion"


def test_mot_de_passe_trop_court_refuse(client):
    reponse = client.post("/premiere-connexion", data={"mot_de_passe": "court", "confirmation": "court"})
    assert reponse.status_code == 422


def test_accueil_exige_la_connexion_puis_s_affiche(client_avec_compte):
    assert client_avec_compte.get("/", follow_redirects=False).headers["location"] == "/connexion"
    assert client_avec_compte.post("/connexion", data={"mot_de_passe": "faux"}).status_code == 401
    reponse = client_avec_compte.post("/connexion", data={"mot_de_passe": MOT_DE_PASSE})
    assert reponse.status_code == 200
    assert "Clarke est en marche" in reponse.text
    assert reponse.text.count("prêt") == 8


def test_https_obligatoire_redirige_le_http(reglages):
    client = TestClient(creer_application(replace(reglages, https_obligatoire=True)))
    reponse = client.get("/connexion", headers={"x-forwarded-proto": "http"}, follow_redirects=False)
    assert reponse.status_code == 308
    assert reponse.headers["location"].startswith("https://")
    assert client.get("/health", headers={"x-forwarded-proto": "http"}).status_code == 200
