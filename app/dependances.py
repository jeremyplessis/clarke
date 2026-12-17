"""Dépendances FastAPI partagées : session BDD, utilisatrice connectée."""

from collections.abc import Iterator

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import Parametres
from app.models import Utilisateur
from app.security import JetonInvalide, lire_jeton

NOM_COOKIE = "clarke_jeton"

_bearer = HTTPBearer(auto_error=False)


def parametres(request: Request) -> Parametres:
    return request.app.state.parametres


def session_bdd(request: Request) -> Iterator[Session]:
    session = request.app.state.sessions()
    try:
        yield session
    finally:
        session.close()


def _utilisatrice(identifiant: str, session: Session) -> Utilisateur | None:
    return session.scalar(select(Utilisateur).where(Utilisateur.identifiant == identifiant))


def utilisatrice_api(
    identifiants: HTTPAuthorizationCredentials | None = Depends(_bearer),
    reglages: Parametres = Depends(parametres),
    session: Session = Depends(session_bdd),
) -> Utilisateur:
    """Exige un jeton ``Authorization: Bearer …`` valide (API)."""
    refus = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Authentification requise",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if identifiants is None or identifiants.scheme.lower() != "bearer":
        raise refus
    try:
        identifiant = lire_jeton(identifiants.credentials, reglages.cle_secrete)
    except JetonInvalide:
        raise refus from None
    utilisatrice = _utilisatrice(identifiant, session)
    if utilisatrice is None:
        raise refus
    return utilisatrice


def utilisatrice_web(request: Request, session: Session) -> Utilisateur | None:
    """Utilisatrice connectée via le cookie des pages web, ou ``None``."""
    try:
        identifiant = lire_jeton(
            request.cookies.get(NOM_COOKIE), request.app.state.parametres.cle_secrete
        )
    except JetonInvalide:
        return None
    return _utilisatrice(identifiant, session)
