"""Restauration de la base Clarke depuis une sauvegarde.

    python -m outils.restaurer                       # liste les sauvegardes disponibles
    python -m outils.restaurer clarke-20270115T020000.sqlite3

La base actuelle n'est jamais détruite : elle est renommée
``…sqlite3.avant-restauration-AAAAMMJJTHHMMSS`` à côté de la nouvelle.
Arrêter Clarke avant de restaurer, le relancer ensuite.
"""

import sys
from pathlib import Path

from app import config
from app.services.sauvegarde import lister, restaurer


def main() -> None:
    reglages = config.charger()
    if len(sys.argv) < 2:
        print(f"Sauvegardes dans {reglages.dossier_sauvegardes} :")
        for horodatage, fichier in lister(reglages.dossier_sauvegardes):
            print(f"  {fichier.name}  ({horodatage:%d/%m/%Y %H:%M})")
        return
    copie = Path(sys.argv[1])
    if not copie.is_absolute():
        copie = reglages.dossier_sauvegardes / copie
    restaurer(copie, reglages.chemin_base)
    print(f"Base restaurée depuis {copie.name} vers {reglages.chemin_base}")


if __name__ == "__main__":
    main()
