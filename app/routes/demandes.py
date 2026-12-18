"""Module demandes (F03) : API REST ``/api/v1/demandes`` et écran ``/demandes`` (pipeline)."""

from datetime import date
from urllib.parse import urlencode

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.dependances import session_bdd, utilisatrice_api, utilisatrice_web
from app.schemas import (
    LIBELLES_CANAL,
    LIBELLES_STATUT,
    LIBELLES_TYPE_SEANCE,
    CanalDemande,
    Demande,
    DemandeCreation,
    DemandeModification,
    PageDemandes,
    StatutDemande,
    TypeSeance,
)
from app.services import demande_service
from app.services.demande_service import ClientInexistant, DemandeEnDouble

routeur_api = APIRouter(prefix="/api/v1/demandes", tags=["demandes"], dependencies=[Depends(utilisatrice_api)])
routeur_web = APIRouter(prefix="/demandes", include_in_schema=False)

INTROUVABLE = "Demande introuvable"
CLIENT_INEXISTANT = "Le client indiqué n'existe pas."


def _erreur_client() -> HTTPException:
    return HTTPException(status_code=422, detail=[{
        "loc": ["body", "client_id"], "msg": CLIENT_INEXISTANT, "type": "client_inexistant",
    }])


def _erreur_doublon(erreur: DemandeEnDouble) -> JSONResponse:
    return JSONResponse(status_code=409, content={
        "detail": "Cette demande est déjà enregistrée.",
        "demande_id": erreur.existante.id if erreur.existante else None,
    })


# --- API ---------------------------------------------------------------------

@routeur_api.get("", response_model=PageDemandes)
def api_lister(
    canal: CanalDemande | None = None,
    type_seance: TypeSeance | None = None,
    statut: StatutDemande | None = None,
    client_id: int | None = None,
    page: int = Query(1, ge=1),
    par_page: int = Query(demande_service.PAR_PAGE, ge=1, le=200),
    session: Session = Depends(session_bdd),
):
    demandes, total, pages = demande_service.lister(session, canal, type_seance, statut, client_id, page, par_page)
    return {
        "elements": [demande_service.en_dict(session, d) for d in demandes],
        "total": total, "page": min(page, pages), "pages": pages, "par_page": par_page,
    }


@routeur_api.post("", response_model=Demande, status_code=status.HTTP_201_CREATED,
                  responses={409: {"description": "Demande identique déjà enregistrée"}})
def api_creer(donnees: DemandeCreation, session: Session = Depends(session_bdd)):
    try:
        demande = demande_service.creer(session, donnees)
    except ClientInexistant:
        raise _erreur_client()
    except DemandeEnDouble as erreur:
        return _erreur_doublon(erreur)
    return demande_service.en_dict(session, demande)


@routeur_api.get("/{demande_id}", response_model=Demande)
def api_detail(demande_id: int, session: Session = Depends(session_bdd)):
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    return demande_service.en_dict(session, demande)


@routeur_api.patch("/{demande_id}", response_model=Demande,
                   responses={409: {"description": "La modification créerait un doublon"}})
def api_modifier(demande_id: int, donnees: DemandeModification, session: Session = Depends(session_bdd)):
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    try:
        demande = demande_service.modifier(session, demande, donnees)
    except ClientInexistant:
        raise _erreur_client()
    except DemandeEnDouble as erreur:
        return _erreur_doublon(erreur)
    return demande_service.en_dict(session, demande)


@routeur_api.delete("/{demande_id}", status_code=status.HTTP_204_NO_CONTENT)
def api_supprimer(demande_id: int, session: Session = Depends(session_bdd)):
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        raise HTTPException(status_code=404, detail=INTROUVABLE)
    demande_service.supprimer(session, demande)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# --- Écran /demandes ---------------------------------------------------------

CHAMPS_FORMULAIRE = ("client_id", "canal", "type_seance", "statut", "date_demande",
                     "contenu_message", "date_reponse", "reponse_envoyee")

MESSAGES_CHAMPS = {
    "client_id": "Choisis la cliente ou le client dans la liste.",
    "canal": "Choisis par où la demande est arrivée.",
    "type_seance": "Choisis un type de séance dans la liste.",
    "statut": "Choisis une étape dans la liste.",
    "date_demande": "Cette date n'est pas valide.",
    "date_reponse": "Cette date n'est pas valide.",
    "contenu_message": "Ce message est trop long.",
    "reponse_envoyee": "Cette réponse est trop longue.",
}
MESSAGE_DOUBLON = "Cette demande existe déjà (même client, même canal, même date et même message)."


def _erreurs_par_champ(erreur: ValidationError) -> dict[str, str]:
    erreurs = {}
    for detail in erreur.errors():
        champ = str(detail["loc"][0]) if detail["loc"] else "formulaire"
        erreurs.setdefault(champ, MESSAGES_CHAMPS.get(champ, "Valeur incorrecte."))
    return erreurs


def _contexte_commun() -> dict:
    return {"canaux": LIBELLES_CANAL, "types_seance": LIBELLES_TYPE_SEANCE,
            "statuts": LIBELLES_STATUT, "onglet": "demandes"}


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
    return {champ: (donnees.get(champ) or "").strip() for champ in CHAMPS_FORMULAIRE}


def _formulaire_page(request, session, demande, valeurs, erreurs, status_code=200):
    return _page(request, "demandes/formulaire.html", {
        "demande": demande, "valeurs": valeurs, "erreurs": erreurs,
        "clients": demande_service.clients_pour_choix(session),
    }, status_code=status_code)


@routeur_web.get("", response_class=HTMLResponse)
def ecran_pipeline(
    request: Request,
    canal: str = "",
    type_seance: str = "",
    tout: bool = False,
    message: str = "",
    session: Session = Depends(session_bdd),
):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    canal_filtre = canal if canal in LIBELLES_CANAL else None
    type_filtre = type_seance if type_seance in LIBELLES_TYPE_SEANCE else None
    colonnes, masquees = demande_service.pipeline(session, canal_filtre, type_filtre, tout)
    filtres = {k: v for k, v in {"canal": canal_filtre, "type_seance": type_filtre}.items() if v}
    retour = "/demandes" + (f"?{urlencode({**filtres, **({'tout': 1} if tout else {})})}"
                            if filtres or tout else "")
    return _page(request, "demandes/pipeline.html", {
        "colonnes": colonnes, "masquees": masquees, "tout": tout,
        "canal_filtre": canal_filtre or "", "type_filtre": type_filtre or "",
        "filtres_actifs": bool(filtres), "query_filtres": urlencode(filtres),
        "total": sum(len(c) for c in colonnes.values()), "message": message, "retour": retour,
        "ordre_statuts": list(LIBELLES_STATUT),
    })


@routeur_web.get("/nouvelle", response_class=HTMLResponse)
def ecran_nouvelle(request: Request, client_id: str = "", session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    valeurs = {"client_id": client_id, "statut": "recue", "date_demande": date.today().isoformat()}
    return _formulaire_page(request, session, None, valeurs, {})


@routeur_web.post("/nouvelle", response_class=HTMLResponse)
async def creer_depuis_ecran(request: Request, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    valeurs = await _formulaire(request)
    try:
        donnees = DemandeCreation(**valeurs)
        demande = demande_service.creer(session, donnees)
    except ValidationError as erreur:
        return _formulaire_page(request, session, None, valeurs, _erreurs_par_champ(erreur), 422)
    except ClientInexistant:
        return _formulaire_page(request, session, None, valeurs, {"client_id": MESSAGES_CHAMPS["client_id"]}, 422)
    except DemandeEnDouble:
        return _formulaire_page(request, session, None, valeurs, {"formulaire": MESSAGE_DOUBLON}, 422)
    return RedirectResponse(f"/demandes/{demande.id}?message=creee", status_code=303)


def _introuvable(request: Request):
    return _page(request, "demandes/introuvable.html", {}, status_code=404)


@routeur_web.get("/{demande_id}", response_class=HTMLResponse)
def ecran_detail(request: Request, demande_id: int, message: str = "", session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        return _introuvable(request)
    return _page(request, "demandes/detail.html",
                 {"d": demande_service.en_dict(session, demande), "message": message})


@routeur_web.get("/{demande_id}/modifier", response_class=HTMLResponse)
def ecran_modifier(request: Request, demande_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        return _introuvable(request)
    valeurs = {champ: getattr(demande, champ) or "" for champ in CHAMPS_FORMULAIRE}
    for champ in ("date_demande", "date_reponse"):
        valeurs[champ] = str(valeurs[champ])[:10]
    valeurs["client_id"] = str(demande.client_id)
    return _formulaire_page(request, session, demande, valeurs, {})


@routeur_web.post("/{demande_id}/modifier", response_class=HTMLResponse)
async def modifier_depuis_ecran(request: Request, demande_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        return _introuvable(request)
    valeurs = await _formulaire(request)
    try:
        if not valeurs["date_demande"]:
            raise ValidationError.from_exception_data("DemandeModification", [
                {"type": "missing", "loc": ("date_demande",), "input": ""}
            ])
        # Une date saisie au jour près ne doit pas écraser l'heure d'origine.
        if str(demande.date_demande)[:10] == valeurs["date_demande"]:
            valeurs_modif = {**valeurs, "date_demande": demande.date_demande}
        else:
            valeurs_modif = valeurs
        if valeurs["date_reponse"] and str(demande.date_reponse or "")[:10] == valeurs["date_reponse"]:
            valeurs_modif = {**valeurs_modif, "date_reponse": demande.date_reponse}
        donnees = DemandeModification(**valeurs_modif)
        demande_service.modifier(session, demande, donnees)
    except ValidationError as erreur:
        return _formulaire_page(request, session, demande, valeurs, _erreurs_par_champ(erreur), 422)
    except ClientInexistant:
        return _formulaire_page(request, session, demande, valeurs, {"client_id": MESSAGES_CHAMPS["client_id"]}, 422)
    except DemandeEnDouble:
        return _formulaire_page(request, session, demande, valeurs, {"formulaire": MESSAGE_DOUBLON}, 422)
    return RedirectResponse(f"/demandes/{demande_id}?message=modifiee", status_code=303)


@routeur_web.post("/{demande_id}/statut")
async def changer_statut_depuis_ecran(request: Request, demande_id: int, session: Session = Depends(session_bdd)):
    """Changement d'étape depuis le pipeline.

    Appelé en JSON par le glisser-déposer (réponse JSON) ou par les boutons
    ◀ ▶ (formulaire classique, réponse = retour au pipeline).
    """
    en_json = "application/json" in request.headers.get("content-type", "")
    if utilisatrice_web(request, session) is None:
        if en_json:
            return JSONResponse({"detail": "Session expirée : reconnecte-toi."}, status_code=401)
        return RedirectResponse("/connexion", status_code=303)
    if en_json:
        corps = await request.json()
        statut_demande, retour = corps.get("statut"), "/demandes"
    else:
        formulaire = await request.form()
        statut_demande, retour = formulaire.get("statut"), formulaire.get("retour") or "/demandes"
    if not retour.startswith("/demandes"):
        retour = "/demandes"
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        if en_json:
            return JSONResponse({"detail": INTROUVABLE}, status_code=404)
        return RedirectResponse(retour, status_code=303)
    if statut_demande not in LIBELLES_STATUT:
        if en_json:
            return JSONResponse({"detail": "Cette étape n'existe pas."}, status_code=422)
        return RedirectResponse(retour, status_code=303)
    demande = demande_service.changer_statut(session, demande, statut_demande)
    if en_json:
        return {"id": demande.id, "statut": demande.statut, "libelle": LIBELLES_STATUT[demande.statut]}
    return RedirectResponse(retour, status_code=303)


@routeur_web.get("/{demande_id}/supprimer", response_class=HTMLResponse)
def ecran_confirmer_suppression(request: Request, demande_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    demande = demande_service.obtenir(session, demande_id)
    if demande is None:
        return _introuvable(request)
    return _page(request, "demandes/supprimer.html", {"d": demande_service.en_dict(session, demande)})


@routeur_web.post("/{demande_id}/supprimer")
def supprimer_depuis_ecran(request: Request, demande_id: int, session: Session = Depends(session_bdd)):
    if (refus := _exiger_connexion(request, session)) is not None:
        return refus
    demande = demande_service.obtenir(session, demande_id)
    if demande is not None:
        demande_service.supprimer(session, demande)
    return RedirectResponse("/demandes?message=supprimee", status_code=303)
