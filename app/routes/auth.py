"""Authentification : jeton JWT pour l'API, connexion par cookie pour les pages.

* ``POST /api/v1/auth/jeton`` (formulaire ``username`` / ``password``) retourne
  un jeton JWT à présenter ensuite en ``Authorization: Bearer <jeton>``.
* ``/premiere-connexion`` : tant qu'aucun compte n'existe, Cécile choisit son
  mot de passe (seul son hash bcrypt est enregistré).
* ``/connexion`` et ``/deconnexion`` : pages web (cookie HttpOnly portant le JWT).
"""

from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import Parametres
from app.dependances import NOM_COOKIE, parametres, session_bdd, utilisatrice_api
from app.models import Utilisateur
from app.security import (
    LONGUEUR_MINIMALE_MOT_DE_PASSE,
    emettre_jeton,
    hasher_mot_de_passe,
    verifier_mot_de_passe,
)

IDENTIFIANT_PAR_DEFAUT = "cecile"

routeur_api = APIRouter(prefix="/api/v1", tags=["authentification"])
routeur_web = APIRouter(include_in_schema=False)


def compte_existe(session: Session) -> bool:
    return session.scalar(select(func.count()).select_from(Utilisateur)) > 0


def authentifier(session: Session, identifiant: str, mot_de_passe: str) -> Utilisateur | None:
    utilisatrice = session.scalar(
        select(Utilisateur).where(Utilisateur.identifiant == identifiant.strip().lower())
    )
    if utilisatrice and verifier_mot_de_passe(mot_de_passe, utilisatrice.mot_de_passe_hash):
        return utilisatrice
    return None


# --- API ---------------------------------------------------------------------

@routeur_api.post("/auth/jeton")
def obtenir_jeton(
    formulaire: OAuth2PasswordRequestForm = Depends(),
    reglages: Parametres = Depends(parametres),
    session: Session = Depends(session_bdd),
) -> dict:
    utilisatrice = authentifier(session, formulaire.username, formulaire.password)
    if utilisatrice is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiant ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    jeton = emettre_jeton(utilisatrice.identifiant, reglages.cle_secrete, reglages.duree_jeton_minutes)
    return {"access_token": jeton, "token_type": "bearer"}


@routeur_api.get("/moi")
def moi(utilisatrice: Utilisateur = Depends(utilisatrice_api)) -> dict:
    """Endpoint protégé minimal : identité portée par le jeton."""
    return {"identifiant": utilisatrice.identifiant}


# --- Pages web ---------------------------------------------------------------

def _poser_cookie(reponse, identifiant: str, reglages: Parametres) -> None:
    reponse.set_cookie(
        NOM_COOKIE,
        emettre_jeton(identifiant, reglages.cle_secrete, reglages.duree_jeton_minutes),
        max_age=reglages.duree_jeton_minutes * 60,
        httponly=True,
        samesite="lax",
        secure=reglages.https_obligatoire,
    )


@routeur_web.get("/premiere-connexion", response_class=HTMLResponse)
def page_premiere_connexion(request: Request, session: Session = Depends(session_bdd)):
    if compte_existe(session):
        return RedirectResponse("/connexion", status_code=303)
    return request.app.state.gabarits.TemplateResponse(
        request, "premiere_connexion.html",
        {"minimum": LONGUEUR_MINIMALE_MOT_DE_PASSE, "erreur": None},
    )


@routeur_web.post("/premiere-connexion", response_class=HTMLResponse)
def creer_compte(
    request: Request,
    mot_de_passe: str = Form(...),
    confirmation: str = Form(...),
    reglages: Parametres = Depends(parametres),
    session: Session = Depends(session_bdd),
):
    if compte_existe(session):
        return RedirectResponse("/connexion", status_code=303)
    erreur = None
    if len(mot_de_passe) < LONGUEUR_MINIMALE_MOT_DE_PASSE:
        erreur = f"Ton mot de passe doit faire au moins {LONGUEUR_MINIMALE_MOT_DE_PASSE} caractères."
    elif mot_de_passe != confirmation:
        erreur = "Les deux mots de passe ne sont pas identiques."
    if erreur:
        return request.app.state.gabarits.TemplateResponse(
            request, "premiere_connexion.html",
            {"minimum": LONGUEUR_MINIMALE_MOT_DE_PASSE, "erreur": erreur},
            status_code=422,
        )
    session.add(Utilisateur(identifiant=IDENTIFIANT_PAR_DEFAUT, mot_de_passe_hash=hasher_mot_de_passe(mot_de_passe)))
    session.commit()
    reponse = RedirectResponse("/", status_code=303)
    _poser_cookie(reponse, IDENTIFIANT_PAR_DEFAUT, reglages)
    return reponse


@routeur_web.get("/connexion", response_class=HTMLResponse)
def page_connexion(request: Request, session: Session = Depends(session_bdd)):
    if not compte_existe(session):
        return RedirectResponse("/premiere-connexion", status_code=303)
    return request.app.state.gabarits.TemplateResponse(request, "connexion.html", {"erreur": None})


@routeur_web.post("/connexion", response_class=HTMLResponse)
def se_connecter(
    request: Request,
    mot_de_passe: str = Form(...),
    reglages: Parametres = Depends(parametres),
    session: Session = Depends(session_bdd),
):
    utilisatrice = authentifier(session, IDENTIFIANT_PAR_DEFAUT, mot_de_passe)
    if utilisatrice is None:
        return request.app.state.gabarits.TemplateResponse(
            request, "connexion.html",
            {"erreur": "Mot de passe incorrect, réessaie."},
            status_code=401,
        )
    reponse = RedirectResponse("/", status_code=303)
    _poser_cookie(reponse, utilisatrice.identifiant, reglages)
    return reponse


@routeur_web.post("/deconnexion")
def se_deconnecter():
    reponse = RedirectResponse("/connexion", status_code=303)
    reponse.delete_cookie(NOM_COOKIE)
    return reponse
