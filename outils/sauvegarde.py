"""Sauvegarde de la base Clarke en ligne de commande.

    python -m outils.sauvegarde            # une sauvegarde maintenant
    python -m outils.sauvegarde --boucle   # chaque nuit à CLARKE_HEURE_SAUVEGARDE (02:00)

Rotation : 30 jours glissants + première copie de chaque mois. Copie externe
rclone si ``CLARKE_RCLONE_DESTINATION`` est défini.
"""

import argparse
import os
import time
from datetime import datetime, timedelta

from app import config
from app.database import initialiser_base
from app.services.sauvegarde import sauvegarde_complete


def prochaine_execution(maintenant: datetime, heure: str) -> datetime:
    heures, minutes = (int(x) for x in heure.split(":"))
    cible = maintenant.replace(hour=heures, minute=minutes, second=0, microsecond=0)
    return cible if cible > maintenant else cible + timedelta(days=1)


def main() -> None:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument("--boucle", action="store_true", help="sauvegarder chaque nuit")
    options = analyseur.parse_args()
    reglages = config.charger()
    initialiser_base(reglages.chemin_base)
    if not options.boucle:
        print(f"Sauvegarde créée : {sauvegarde_complete(reglages.chemin_base, reglages.dossier_sauvegardes)}")
        return
    heure = os.environ.get("CLARKE_HEURE_SAUVEGARDE", "02:00")
    while True:
        attente = prochaine_execution(datetime.now(), heure) - datetime.now()
        print(f"Prochaine sauvegarde dans {attente}", flush=True)
        time.sleep(max(attente.total_seconds(), 1))
        copie = sauvegarde_complete(reglages.chemin_base, reglages.dossier_sauvegardes)
        print(f"Sauvegarde créée : {copie}", flush=True)


if __name__ == "__main__":
    main()
