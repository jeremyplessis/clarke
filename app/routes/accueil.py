"""Page d'accueil minimale (F01) : prouve que Clarke répond et que tout est en place.

Elle sera remplacée par le tableau de bord unifié (F11).
"""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import Parametres
from app.database import TABLES_REFERENCE
from app.dependances import parametres, session_bdd, utilisatrice_web
from app.routes.auth import compte_existe
from app.services import sauvegarde
from app.version import version

routeur = APIRouter(include_in_schema=False)

LIBELLES_TABLES = {
    "clients": "Clients",
    "demandes": "Demandes",
    "seances": "Séances",
    "factures": "Factures",
    "ecritures": "Écritures comptables",
    "comptes": "Comptes",
    "oeuvres": "Œuvres",
    "kpis": "Indicateurs (KPI)",
}


def _etat(session: Session, reglages: Parametres) -> dict:
    presentes = {
        ligne[0]
        for ligne in session.execute(text("SELECT name FROM sqlite_master WHERE type = 'table'"))
    }
    return {
        "version": version(),
        "environnement": reglages.environnement,
        "tables": [(LIBELLES_TABLES[t], t in presentes) for t in TABLES_REFERENCE],
        "derniere_sauvegarde": sauvegarde.derniere_sauvegarde(reglages.dossier_sauvegardes),
        "dossier_sauvegardes": reglages.dossier_sauvegardes,
    }


@routeur.get("/", response_class=HTMLResponse)
def accueil(request: Request, reglages: Parametres = Depends(parametres), session: Session = Depends(session_bdd)):
    if not compte_existe(session):
        return RedirectResponse("/premiere-connexion", status_code=303)
    if utilisatrice_web(request, session) is None:
        return RedirectResponse("/connexion", status_code=303)
    return request.app.state.gabarits.TemplateResponse(
        request, "accueil.html", {**_etat(session, reglages), "message": request.query_params.get("message"), "onglet": "accueil"}
    )


@routeur.post("/sauvegarder")
def sauvegarder_maintenant(request: Request, reglages: Parametres = Depends(parametres), session: Session = Depends(session_bdd)):
    if utilisatrice_web(request, session) is None:
        return RedirectResponse("/connexion", status_code=303)
    sauvegarde.sauvegarde_complete(reglages.chemin_base, reglages.dossier_sauvegardes)
    return RedirectResponse("/?message=sauvegarde", status_code=303)
