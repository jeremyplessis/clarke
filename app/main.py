"""Point d'entrée de Clarke (application FastAPI)."""

import os
from datetime import datetime, timedelta

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app import config
from app.database import creer_moteur, fabrique_sessions, initialiser_base
from app.routes import accueil, auth, clients, demandes, sante
from app.services import sauvegarde
from app.version import version

DOSSIER_APP = config.RACINE / "app"


def _sauvegarde_au_demarrage(reglages: config.Parametres) -> None:
    """Sur le poste de Cécile (dev), le Mac n'est pas allumé la nuit : on
    sauvegarde au démarrage si la dernière copie a plus de 24 h."""
    if reglages.environnement != "dev" or not reglages.chemin_base.exists():
        return
    derniere = sauvegarde.derniere_sauvegarde(reglages.dossier_sauvegardes)
    if derniere is None or datetime.now() - derniere > timedelta(hours=24):
        sauvegarde.sauvegarde_complete(reglages.chemin_base, reglages.dossier_sauvegardes)


def date_fr(valeur) -> str:
    """« 2026-12-18T09:10:00 » → « 18/12/2026 » (gabarits)."""
    if not valeur:
        return "—"
    texte = str(valeur)
    if len(texte) < 10:
        return texte
    return f"{texte[8:10]}/{texte[5:7]}/{texte[:4]}"


def creer_application(reglages: config.Parametres | None = None) -> FastAPI:
    reglages = reglages or config.charger()
    initialiser_base(reglages.chemin_base)
    _sauvegarde_au_demarrage(reglages)

    application = FastAPI(title="Clarke", version=version(), docs_url="/api/docs", redoc_url=None)
    application.state.parametres = reglages
    application.state.sessions = fabrique_sessions(creer_moteur(reglages.url_base))
    application.state.gabarits = Jinja2Templates(directory=DOSSIER_APP / "templates")
    application.state.gabarits.env.globals["version"] = version()
    application.state.gabarits.env.globals["environnement"] = reglages.environnement
    application.state.gabarits.env.filters["date_fr"] = date_fr

    if reglages.https_obligatoire:
        @application.middleware("http")
        async def rediriger_vers_https(request: Request, appel_suivant):
            protocole = request.headers.get("x-forwarded-proto", request.url.scheme)
            if protocole == "http" and request.url.path != "/health":
                return RedirectResponse(str(request.url.replace(scheme="https")), status_code=308)
            return await appel_suivant(request)

    application.mount("/static", StaticFiles(directory=DOSSIER_APP / "static"), name="static")
    application.include_router(sante.routeur)
    application.include_router(auth.routeur_api)
    application.include_router(auth.routeur_web)
    application.include_router(accueil.routeur)
    application.include_router(clients.routeur_api)
    application.include_router(clients.routeur_web)
    application.include_router(demandes.routeur_api)
    application.include_router(demandes.routeur_web)
    return application


def lancer() -> None:
    """Lance le serveur (commande ``clarke`` ou ``python -m app.main``)."""
    import uvicorn

    uvicorn.run(
        "app.main:creer_application",
        factory=True,
        host=os.environ.get("CLARKE_HOTE", "127.0.0.1"),
        port=int(os.environ.get("CLARKE_PORT", "8000")),
        proxy_headers=True,
        forwarded_allow_ips="*",
    )


if __name__ == "__main__":
    lancer()
