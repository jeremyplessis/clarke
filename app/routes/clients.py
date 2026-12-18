"""Module clients (F02) : API REST ``/api/v1/clients`` et écran ``/clients``."""

from urllib.parse import urlencode

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.dependances import session_bdd, utilisatrice_api, utilisatrice_web
from app.schemas import (
    LIBELLES_SOURCE,
    LIBELLES_STATUT,
    LIBELLES_TYPE_SEANCE,
    LIBELLES_TYPE,
    Client,
    ClientCreation,
    ClientDetail,
    ClientModification,
    PageClients,
    SourceClient,
    TypeClient,
)
from app.services import client_service

routeur_api = APIRouter(prefix="/api/v1/clients", tags=["clients"], dependencies=[Depends(utilisatrice_api)])
routeur_web = APIRouter(prefix="/clients", include_in_schema=False)

INTROUVABLE = "Client introuvable"


# --- API ---------------------------------------------------------------------

@routeur_api.get("", response_model=PageClients)
def api_lister(
    q: str | None = None,
    type: TypeClient | None = None,
    source: SourceClient | None = None,
    page: int = Query(1, ge=1),
    par_page: int = Query(client_service.PAR_PAGE, ge=1, le=200),
    session: Session = Depends(session_bdd),
):
    clients, total, pages = client_service.lister(session, q, type, source, page, par_page)
    return {"elements": clients, "total": total, "page": min(page, pages), "pages": pages, "par_page": par_page}


@routeur_api.post("", response_model=Client, status_code=status.HTTP_201_CREATED)
def api_creer(donnees: ClientCreation, session: Session = Depends(session_bdd)):
    return client_service.creer(session, donnees)


@routeur_api.get("/{client_id}", response_model=ClientDetail)
def api_detail(client_id: int, session: Session = Depends(session_bdd)):
    client = client_service.obtenir(session, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    return {**Client.model_validate(client).model_dump(), **client_service.historique(session, client_id)}


@routeur_api.patch("/{client_id}", response_model=Client)
def api_modifier(client_id: int, donnees: ClientModification, session: Session = Depends(session_bdd)):
    client = client_service.obtenir(session, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    return client_service.modifier(session, client, donnees)


@routeur_api.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def api_effacer(client_id: int, session: Session = Depends(session_bdd)):
    client = client_service.obtenir(session, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    client_service.effacer(session, client)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# --- Écran /clients ----------------------------------------------------------

CHAMPS_FORMULAIRE = ("nom", "prenom", "email", "telephone", "type", "source", "date_naissance", "notes")

MESSAGES_CHAMPS = {
    "nom": "Le nom est obligatoire.",
    "email": "Cette adresse e-mail n'a pas l'air valide (il manque peut-être un @ ou un point).",
    "date_naissance": "Cette date n'est pas valide.",
    "type": "Choisis un type dans la liste.",
    "source": "Choisis une provenance dans la liste.",
}


def _erreurs_par_champ(erreur: ValidationError) -> dict[str, str]:
    erreurs = {}
    for detail in erreur.errors():
        champ = str(detail["loc"][0]) if detail["loc"] else "formulaire"
        erreurs.setdefault(champ, MESSAGES_CHAMPS.get(champ, "Valeur incorrecte."))
    return erreurs


def _contexte_commun() -> dict:
    return {"types": LIBELLES_TYPE, "sources": LIBELLES_SOURCE, "onglet": "clients",
            "types_seance": LIBELLES_TYPE_SEANCE, "statuts": LIBELLES_STATUT}


def _page(request: Request, gabarit: str, contexte: dict, status_code: int = 200):
    return request.app.state.gabarits.TemplateResponse(
        request, gabarit, {**_contexte_commun(), **contexte}, status_code=status_code
    )


def _exiger_connexion(request: Request, session: Session):
    if utilisatrice_web(request, session) is None:
        return RedirectResponse("/connexion", status_code=303)
    return None


async def _formulaire(request: Request) -> dict:
    donnees = await request.form()
    return {champ: donnees.get(champ, "") for champ in CHAMPS_FORMULAIRE}


@routeur_web.get("", response_class=HTMLResponse)
def ecran_liste(
    request: Request,
    q: str = "",
    type: str = "",
    source: str = "",
    page: int = 1,
    message: str = "",
    session: Session = Depends(session_bdd),
):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    type_filtre = type if type in LIBELLES_TYPE else None
    source_filtre = source if source in LIBELLES_SOURCE else None
    clients, total, pages = client_service.lister(session, q, type_filtre, source_filtre, page)
    filtres = {k: v for k, v in {"q": q, "type": type_filtre, "source": source_filtre}.items() if v}
    return _page(request, "clients/liste.html", {
        "clients": clients, "total": total, "page": min(max(page, 1), pages), "pages": pages,
        "q": q, "type_filtre": type_filtre or "", "source_filtre": source_filtre or "",
        "filtres_actifs": bool(filtres), "query_filtres": urlencode(filtres), "message": message,
    })


@routeur_web.get("/nouveau", response_class=HTMLResponse)
def ecran_nouveau(request: Request, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    return _page(request, "clients/formulaire.html", {"client": None, "valeurs": {"type": "particulier"}, "erreurs": {}})


@routeur_web.post("/nouveau", response_class=HTMLResponse)
async def creer_depuis_ecran(request: Request, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    valeurs = await _formulaire(request)
    try:
        donnees = ClientCreation(**valeurs)
    except ValidationError as erreur:
        return _page(request, "clients/formulaire.html",
                     {"client": None, "valeurs": valeurs, "erreurs": _erreurs_par_champ(erreur)}, status_code=422)
    client = client_service.creer(session, donnees)
    return RedirectResponse(f"/clients/{client.id}?message=cree", status_code=303)


@routeur_web.get("/{client_id}", response_class=HTMLResponse)
def ecran_detail(request: Request, client_id: int, message: str = "", session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    client = client_service.obtenir(session, client_id)
    if client is None:
        return _page(request, "clients/introuvable.html", {}, status_code=404)
    return _page(request, "clients/detail.html",
                 {"client": client, "message": message, **client_service.historique(session, client_id)})


@routeur_web.get("/{client_id}/modifier", response_class=HTMLResponse)
def ecran_modifier(request: Request, client_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    client = client_service.obtenir(session, client_id)
    if client is None:
        return _page(request, "clients/introuvable.html", {}, status_code=404)
    valeurs = {champ: getattr(client, champ) or "" for champ in CHAMPS_FORMULAIRE}
    return _page(request, "clients/formulaire.html", {"client": client, "valeurs": valeurs, "erreurs": {}})


@routeur_web.post("/{client_id}/modifier", response_class=HTMLResponse)
async def modifier_depuis_ecran(request: Request, client_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    client = client_service.obtenir(session, client_id)
    if client is None:
        return _page(request, "clients/introuvable.html", {}, status_code=404)
    valeurs = await _formulaire(request)
    try:
        if not valeurs["nom"].strip():
            raise ValidationError.from_exception_data("ClientModification", [
                {"type": "missing", "loc": ("nom",), "input": ""}
            ])
        # Tous les champs du formulaire sont envoyés : un champ vidé efface la valeur.
        donnees = ClientModification(**valeurs)
    except ValidationError as erreur:
        return _page(request, "clients/formulaire.html",
                     {"client": client, "valeurs": valeurs, "erreurs": _erreurs_par_champ(erreur)}, status_code=422)
    client_service.modifier(session, client, donnees)
    return RedirectResponse(f"/clients/{client_id}?message=modifie", status_code=303)


@routeur_web.get("/{client_id}/supprimer", response_class=HTMLResponse)
def ecran_confirmer_suppression(request: Request, client_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    client = client_service.obtenir(session, client_id)
    if client is None:
        return _page(request, "clients/introuvable.html", {}, status_code=404)
    return _page(request, "clients/supprimer.html",
                 {"client": client, "rattachees": client_service.nombre_donnees_rattachees(session, client_id)})


@routeur_web.post("/{client_id}/supprimer")
def supprimer_depuis_ecran(request: Request, client_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    client = client_service.obtenir(session, client_id)
    if client is not None:
        client_service.effacer(session, client)
    return RedirectResponse("/clients?message=supprime", status_code=303)
