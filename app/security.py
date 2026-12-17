"""Mots de passe (bcrypt) et jetons d'accès (JWT signés HS256)."""

from datetime import UTC, datetime, timedelta

import bcrypt
import jwt

ALGORITHME = "HS256"
LONGUEUR_MINIMALE_MOT_DE_PASSE = 10


class JetonInvalide(Exception):
    """Jeton absent, mal formé, mal signé ou expiré."""


def hasher_mot_de_passe(mot_de_passe: str) -> str:
    return bcrypt.hashpw(mot_de_passe.encode("utf-8"), bcrypt.gensalt()).decode("ascii")


def verifier_mot_de_passe(mot_de_passe: str, hash_enregistre: str) -> bool:
    try:
        return bcrypt.checkpw(mot_de_passe.encode("utf-8"), hash_enregistre.encode("ascii"))
    except ValueError:
        return False


def emettre_jeton(identifiant: str, cle: str, duree_minutes: int) -> str:
    maintenant = datetime.now(UTC)
    charge = {
        "sub": identifiant,
        "iat": maintenant,
        "exp": maintenant + timedelta(minutes=duree_minutes),
    }
    return jwt.encode(charge, cle, algorithm=ALGORITHME)


def lire_jeton(jeton: str | None, cle: str) -> str:
    """Retourne l'identifiant porté par le jeton, ou lève ``JetonInvalide``."""
    if not jeton:
        raise JetonInvalide("jeton absent")
    try:
        charge = jwt.decode(jeton, cle, algorithms=[ALGORITHME], options={"require": ["exp", "sub"]})
    except jwt.PyJWTError as erreur:
        raise JetonInvalide(str(erreur)) from erreur
    return charge["sub"]
