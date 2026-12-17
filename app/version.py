"""Numéro de version affiché par Clarke (``GET /health``, pied de page).

Ordre de recherche : variable ``CLARKE_VERSION`` (image Docker), puis tag git
le plus proche (``vAAAAMMJJTHHMM``, éventuellement suivi du nombre de commits
depuis ce tag), puis la version du paquet.
"""

import os
import subprocess
from functools import lru_cache

from app.config import RACINE

VERSION_PAQUET = "0.1.0"


@lru_cache(maxsize=1)
def version() -> str:
    if os.environ.get("CLARKE_VERSION"):
        return os.environ["CLARKE_VERSION"]
    try:
        resultat = subprocess.run(
            ["git", "describe", "--tags", "--always", "--dirty"],
            cwd=RACINE, capture_output=True, text=True, timeout=5, check=True,
        )
        if resultat.stdout.strip():
            return resultat.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return VERSION_PAQUET
