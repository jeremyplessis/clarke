from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import Parametres
from app.main import creer_application


@pytest.fixture
def reglages(tmp_path: Path) -> Parametres:
    return Parametres(
        environnement="dev",
        chemin_base=tmp_path / "clarke-test.sqlite3",
        cle_secrete="cle-de-test-suffisamment-longue-pour-hs256",
        duree_jeton_minutes=60,
        dossier_sauvegardes=tmp_path / "sauvegardes",
        https_obligatoire=False,
    )


@pytest.fixture
def client(reglages: Parametres) -> TestClient:
    return TestClient(creer_application(reglages))


MOT_DE_PASSE = "un-mot-de-passe-solide"


@pytest.fixture
def client_avec_compte(client: TestClient) -> TestClient:
    reponse = client.post(
        "/premiere-connexion",
        data={"mot_de_passe": MOT_DE_PASSE, "confirmation": MOT_DE_PASSE},
        follow_redirects=False,
    )
    assert reponse.status_code == 303
    client.cookies.clear()
    return client
