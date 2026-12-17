"""Configuration de Clarke, lue dans les variables d'environnement.

Chaque environnement (dev, recette, prod) a son propre fichier de variables
dans ``env/`` (voir ``env/*.env.example``). Aucun secret n'est versionné.
"""

import os
import secrets
from dataclasses import dataclass
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

ENVIRONNEMENTS = ("dev", "recette", "prod")


@dataclass(frozen=True)
class Parametres:
    environnement: str
    chemin_base: Path
    cle_secrete: str
    duree_jeton_minutes: int
    dossier_sauvegardes: Path
    https_obligatoire: bool

    @property
    def url_base(self) -> str:
        return f"sqlite:///{self.chemin_base}"


def _cle_secrete(environnement: str, dossier_donnees: Path) -> str:
    """Clé de signature des jetons JWT.

    En recette/prod, ``CLARKE_CLE_SECRETE`` est obligatoire. En dev (poste de
    Cécile), une clé aléatoire est générée une fois et conservée à côté de la
    base, pour que les connexions survivent à un redémarrage.
    """
    cle = os.environ.get("CLARKE_CLE_SECRETE")
    if cle:
        return cle
    if environnement != "dev":
        raise RuntimeError(
            "CLARKE_CLE_SECRETE doit être définie en recette et en prod "
            "(voir env/recette.env.example)."
        )
    fichier = dossier_donnees / ".cle_secrete"
    if fichier.exists():
        return fichier.read_text().strip()
    dossier_donnees.mkdir(parents=True, exist_ok=True)
    cle = secrets.token_urlsafe(48)
    fichier.write_text(cle)
    fichier.chmod(0o600)
    return cle


def charger() -> Parametres:
    environnement = os.environ.get("CLARKE_ENV", "dev")
    if environnement not in ENVIRONNEMENTS:
        raise RuntimeError(
            f"CLARKE_ENV={environnement!r} inconnu (attendu : {', '.join(ENVIRONNEMENTS)})"
        )
    dossier_donnees = Path(os.environ.get("CLARKE_DONNEES", RACINE / "donnees"))
    chemin_base = Path(
        os.environ.get("CLARKE_BASE", dossier_donnees / f"clarke-{environnement}.sqlite3")
    )
    return Parametres(
        environnement=environnement,
        chemin_base=chemin_base,
        cle_secrete=_cle_secrete(environnement, chemin_base.parent),
        duree_jeton_minutes=int(os.environ.get("CLARKE_DUREE_JETON_MINUTES", "720")),
        dossier_sauvegardes=Path(
            os.environ.get("CLARKE_SAUVEGARDES", chemin_base.parent / "sauvegardes")
        ),
        https_obligatoire=environnement == "prod"
        or os.environ.get("CLARKE_HTTPS_OBLIGATOIRE") == "1",
    )
