"""Sauvegardes de la base SQLite : copie à chaud, rotation, envoi externe.

* La copie utilise l'API de sauvegarde de SQLite : elle est cohérente même
  si l'application est en train d'écrire, sans interrompre le service.
* Rotation : on garde toutes les copies des 30 derniers jours, plus la
  première copie de chaque mois (copie mensuelle longue durée).
* Copie externe : si ``CLARKE_RCLONE_DESTINATION`` est défini (ex.
  ``nas:clarke/sauvegardes``), le dossier est synchronisé vers ce stockage
  avec rclone après chaque sauvegarde.
"""

import os
import re
import shutil
import sqlite3
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

MOTIF = re.compile(r"^clarke-(\d{8}T\d{6})\.sqlite3$")
RETENTION_JOURS = 30


def _horodatage(fichier: Path) -> datetime | None:
    correspondance = MOTIF.match(fichier.name)
    if not correspondance:
        return None
    return datetime.strptime(correspondance.group(1), "%Y%m%dT%H%M%S")


def lister(dossier: Path) -> list[tuple[datetime, Path]]:
    if not dossier.exists():
        return []
    copies = [(_horodatage(f), f) for f in dossier.iterdir()]
    return sorted((h, f) for h, f in copies if h is not None)


def derniere_sauvegarde(dossier: Path) -> datetime | None:
    copies = lister(dossier)
    return copies[-1][0] if copies else None


def sauvegarder(chemin_base: Path, dossier: Path, maintenant: datetime | None = None) -> Path:
    maintenant = maintenant or datetime.now()
    dossier.mkdir(parents=True, exist_ok=True)
    cible = dossier / f"clarke-{maintenant:%Y%m%dT%H%M%S}.sqlite3"
    source = sqlite3.connect(chemin_base)
    destination = sqlite3.connect(cible)
    try:
        source.backup(destination)
    finally:
        destination.close()
        source.close()
    return cible


def appliquer_rotation(dossier: Path, maintenant: datetime | None = None) -> list[Path]:
    """Supprime les copies hors rétention et retourne la liste des supprimées."""
    maintenant = maintenant or datetime.now()
    limite = maintenant - timedelta(days=RETENTION_JOURS)
    premieres_du_mois: dict[str, Path] = {}
    for horodatage, fichier in lister(dossier):
        premieres_du_mois.setdefault(f"{horodatage:%Y-%m}", fichier)
    conservees_mensuelles = set(premieres_du_mois.values())
    supprimees = []
    for horodatage, fichier in lister(dossier):
        if horodatage < limite and fichier not in conservees_mensuelles:
            fichier.unlink()
            supprimees.append(fichier)
    return supprimees


def envoyer_externe(dossier: Path) -> bool:
    """Copie le dossier vers le stockage externe rclone, s'il est configuré."""
    destination = os.environ.get("CLARKE_RCLONE_DESTINATION")
    if not destination:
        return False
    if shutil.which("rclone") is None:
        raise RuntimeError("CLARKE_RCLONE_DESTINATION est défini mais rclone est introuvable")
    subprocess.run(["rclone", "copy", str(dossier), destination], check=True)
    return True


def sauvegarde_complete(chemin_base: Path, dossier: Path, maintenant: datetime | None = None) -> Path:
    copie = sauvegarder(chemin_base, dossier, maintenant)
    appliquer_rotation(dossier, maintenant)
    envoyer_externe(dossier)
    return copie


def restaurer(copie: Path, chemin_base: Path) -> None:
    """Remplace la base par une copie (la base actuelle est mise de côté)."""
    with sqlite3.connect(copie) as controle:
        if controle.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise RuntimeError(f"{copie} est corrompue : restauration annulée")
    if chemin_base.exists():
        chemin_base.replace(chemin_base.with_suffix(f".avant-restauration-{datetime.now():%Y%m%dT%H%M%S}"))
    chemin_base.parent.mkdir(parents=True, exist_ok=True)
    source = sqlite3.connect(copie)
    destination = sqlite3.connect(chemin_base)
    try:
        source.backup(destination)
    finally:
        destination.close()
        source.close()
