"""Sauvegardes : copie horodatée, rotation 30 jours + mensuelle, restauration."""

import sqlite3
from datetime import datetime, timedelta

from fastapi.testclient import TestClient

from app.database import initialiser_base
from app.main import creer_application
from app.services import sauvegarde


def _base_avec_un_client(chemin, nom="Durand"):
    initialiser_base(chemin)
    with sqlite3.connect(chemin) as connexion:
        connexion.execute("INSERT INTO clients (nom) VALUES (?)", (nom,))


def test_sauvegarde_horodatee_et_lisible(tmp_path):
    base = tmp_path / "clarke.sqlite3"
    _base_avec_un_client(base)
    copie = sauvegarde.sauvegarder(base, tmp_path / "sauv", datetime(2027, 1, 15, 2, 0, 0))
    assert copie.name == "clarke-20270115T020000.sqlite3"
    assert sqlite3.connect(copie).execute("SELECT nom FROM clients").fetchall() == [("Durand",)]


def test_rotation_30_jours_plus_une_copie_par_mois(tmp_path):
    base = tmp_path / "clarke.sqlite3"
    _base_avec_un_client(base)
    dossier = tmp_path / "sauv"
    debut = datetime(2027, 1, 1, 2, 0, 0)
    for jour in range(90):  # une sauvegarde par nuit pendant 90 jours
        sauvegarde.sauvegarde_complete(base, dossier, debut + timedelta(days=jour))
    restantes = [h for h, _ in sauvegarde.lister(dossier)]
    maintenant = debut + timedelta(days=89)
    recentes = [h for h in restantes if h >= maintenant - timedelta(days=30)]
    anciennes = [h for h in restantes if h < maintenant - timedelta(days=30)]
    assert len(recentes) == 31
    assert anciennes == [datetime(2027, 1, 1, 2), datetime(2027, 2, 1, 2)]


def test_restauration_sur_environnement_vierge(tmp_path, reglages):
    base = tmp_path / "prod.sqlite3"
    _base_avec_un_client(base, "Bernard")
    copie = sauvegarde.sauvegarder(base, tmp_path / "sauv")
    cible = tmp_path / "vierge" / "clarke.sqlite3"
    sauvegarde.restaurer(copie, cible)
    assert sqlite3.connect(cible).execute("SELECT nom FROM clients").fetchall() == [("Bernard",)]
    reglages_vierges = reglages.__class__(**{**reglages.__dict__, "chemin_base": cible})
    client = TestClient(creer_application(reglages_vierges))
    assert client.get("/health").json()["status"] == "ok"


def test_sauvegarde_automatique_au_demarrage_en_dev(reglages):
    initialiser_base(reglages.chemin_base)
    creer_application(reglages)
    assert sauvegarde.derniere_sauvegarde(reglages.dossier_sauvegardes) is not None
