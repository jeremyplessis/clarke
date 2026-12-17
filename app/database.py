"""Connexion à la base SQLite et initialisation / migration du schéma.

* Base inexistante ou vide : application de ``db/schema.sql`` (schéma complet),
  puis la version du schéma (``PRAGMA user_version``) est positionnée sur le
  numéro de la dernière migration connue.
* Base existante : application, dans l'ordre, des scripts
  ``db/migrations/NNNN_*.sql`` dont le numéro dépasse ``user_version``.
"""

import re
import sqlite3
from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.config import RACINE

FICHIER_SCHEMA = RACINE / "db" / "schema.sql"
DOSSIER_MIGRATIONS = RACINE / "db" / "migrations"

TABLES_REFERENCE = (
    "clients", "demandes", "seances", "factures",
    "ecritures", "comptes", "oeuvres", "kpis",
)


def migrations_disponibles() -> list[tuple[int, Path]]:
    resultats = []
    for fichier in sorted(DOSSIER_MIGRATIONS.glob("*.sql")):
        correspondance = re.match(r"^(\d{4})_", fichier.name)
        if correspondance:
            resultats.append((int(correspondance.group(1)), fichier))
    return resultats


def initialiser_base(chemin: Path) -> None:
    """Crée ou met à jour le schéma de la base située à ``chemin``."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    connexion = sqlite3.connect(chemin)
    try:
        connexion.execute("PRAGMA foreign_keys = ON")
        tables = {
            ligne[0]
            for ligne in connexion.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        migrations = migrations_disponibles()
        derniere = migrations[-1][0] if migrations else 0
        if not tables.intersection(TABLES_REFERENCE):
            connexion.executescript(FICHIER_SCHEMA.read_text(encoding="utf-8"))
            connexion.execute(f"PRAGMA user_version = {derniere}")
        else:
            version = connexion.execute("PRAGMA user_version").fetchone()[0]
            for numero, fichier in migrations:
                if numero > version:
                    connexion.executescript(fichier.read_text(encoding="utf-8"))
                    connexion.execute(f"PRAGMA user_version = {numero}")
        connexion.commit()
    finally:
        connexion.close()


def creer_moteur(url: str) -> Engine:
    moteur = create_engine(url, connect_args={"check_same_thread": False})

    @event.listens_for(moteur, "connect")
    def _activer_cles_etrangeres(connexion_dbapi, _enregistrement):
        curseur = connexion_dbapi.cursor()
        curseur.execute("PRAGMA foreign_keys = ON")
        curseur.close()

    return moteur


def fabrique_sessions(moteur: Engine) -> sessionmaker[Session]:
    return sessionmaker(bind=moteur, autoflush=False, expire_on_commit=False)
