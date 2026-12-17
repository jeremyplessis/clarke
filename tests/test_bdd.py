"""Base de données de référence : 8 tables, contraintes, intégrité, migrations."""

import sqlite3

import pytest

from app import database
from app.database import TABLES_REFERENCE, initialiser_base


def _connexion(chemin):
    connexion = sqlite3.connect(chemin)
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion


def test_base_inexistante_creee_avec_les_8_tables(tmp_path):
    chemin = tmp_path / "neuve.sqlite3"
    assert not chemin.exists()
    initialiser_base(chemin)
    tables = {
        ligne[0]
        for ligne in _connexion(chemin).execute("SELECT name FROM sqlite_master WHERE type='table'")
    }
    assert set(TABLES_REFERENCE) <= tables
    assert len(TABLES_REFERENCE) == 8


def test_colonnes_conformes_a_l_annexe_a1(tmp_path):
    chemin = tmp_path / "b.sqlite3"
    initialiser_base(chemin)
    colonnes = {r[1] for r in _connexion(chemin).execute("PRAGMA table_info(factures)")}
    assert colonnes >= {
        "id", "client_id", "seance_id", "numero", "type", "date_emission", "montant_ht",
        "montant_tva", "montant_ttc", "statut", "moyen_paiement", "date_paiement",
        "fotostudio_id", "created_at",
    }


def test_demande_sans_client_existant_rejetee(tmp_path):
    chemin = tmp_path / "b.sqlite3"
    initialiser_base(chemin)
    connexion = _connexion(chemin)
    with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY"):
        connexion.execute(
            "INSERT INTO demandes (client_id, canal, date_demande) VALUES (999, 'formulaire', '2027-01-05')"
        )


def test_demande_avec_client_existant_acceptee(tmp_path):
    chemin = tmp_path / "b.sqlite3"
    initialiser_base(chemin)
    connexion = _connexion(chemin)
    client_id = connexion.execute("INSERT INTO clients (nom) VALUES ('Dupont')").lastrowid
    connexion.execute(
        "INSERT INTO demandes (client_id, canal, date_demande) VALUES (?, 'formulaire', '2027-01-05')",
        (client_id,),
    )
    assert connexion.execute("SELECT statut FROM demandes").fetchone()[0] == "recue"


@pytest.mark.parametrize(
    "requete",
    [
        "INSERT INTO clients (nom, type) VALUES ('X', 'inconnu')",
        "INSERT INTO comptes (code, libelle, type) VALUES ('999', 'X', 'inconnu')",
        "INSERT INTO oeuvres (titre, statut) VALUES ('X', 'perdue')",
    ],
)
def test_valeurs_non_autorisees_rejetees(tmp_path, requete):
    chemin = tmp_path / "b.sqlite3"
    initialiser_base(chemin)
    with pytest.raises(sqlite3.IntegrityError, match="CHECK"):
        _connexion(chemin).execute(requete)


def test_initialisation_idempotente_et_donnees_conservees(tmp_path):
    chemin = tmp_path / "b.sqlite3"
    initialiser_base(chemin)
    connexion = _connexion(chemin)
    connexion.execute("INSERT INTO clients (nom) VALUES ('Martin')")
    connexion.commit()
    connexion.close()
    initialiser_base(chemin)
    assert _connexion(chemin).execute("SELECT nom FROM clients").fetchall() == [("Martin",)]


def test_migrations_appliquees_dans_l_ordre(tmp_path, monkeypatch):
    dossier = tmp_path / "migrations"
    dossier.mkdir()
    chemin = tmp_path / "b.sqlite3"
    monkeypatch.setattr(database, "DOSSIER_MIGRATIONS", dossier)
    initialiser_base(chemin)  # base neuve : aucune migration connue
    (dossier / "0001_ajout_colonne.sql").write_text("ALTER TABLE clients ADD COLUMN civilite TEXT;")
    initialiser_base(chemin)
    connexion = _connexion(chemin)
    assert "civilite" in {r[1] for r in connexion.execute("PRAGMA table_info(clients)")}
    assert connexion.execute("PRAGMA user_version").fetchone()[0] == 1
    connexion.close()
    initialiser_base(chemin)  # rejouée sans erreur : la migration n'est pas réappliquée
