"""Logique métier du suivi des demandes (F03).

Partagée par l'API ``/api/v1/demandes`` (utilisée par le hub, flow F09) et
par l'écran ``/demandes`` (pipeline). Le pipeline n'impose aucun ordre entre
statuts : seules les valeurs sont contrôlées.
"""

from datetime import date, datetime, timedelta
from math import ceil

from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Client, Demande, Seance
from app.schemas import LIBELLES_STATUT, DemandeCreation, DemandeModification

PAR_PAGE = 50
#: Les demandes acceptées ou refusées plus anciennes que cette durée sont
#: masquées du pipeline par défaut (le bouton « Tout afficher » les montre).
JOURS_RECENTS = 180
STATUTS_CLOS = ("acceptee", "refusee")


class ClientInexistant(Exception):
    """Le client indiqué n'existe pas."""


class DemandeEnDouble(Exception):
    """Une demande identique (client, canal, date, message) existe déjà."""

    def __init__(self, existante: Demande):
        super().__init__("Demande déjà enregistrée")
        self.existante = existante


def _maintenant() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def _iso(valeur: datetime | date | None) -> str | None:
    if valeur is None:
        return None
    if isinstance(valeur, datetime):
        return valeur.replace(tzinfo=None, microsecond=0).isoformat()
    return valeur.isoformat()


def nom_client(client: Client | None) -> str:
    if client is None:
        return "?"
    return " ".join(p for p in (client.prenom, client.nom) if p)


def en_dict(session: Session, demande: Demande) -> dict:
    client = session.get(Client, demande.client_id)
    return {
        "id": demande.id,
        "client_id": demande.client_id,
        "client_nom": nom_client(client),
        "canal": demande.canal,
        "type_seance": demande.type_seance,
        "statut": demande.statut,
        "contenu_message": demande.contenu_message,
        "date_demande": demande.date_demande,
        "date_reponse": demande.date_reponse,
        "reponse_envoyee": demande.reponse_envoyee,
        "created_at": demande.created_at,
    }


def _conditions(canal, type_seance, statut, client_id, recentes_seulement):
    conditions = []
    if canal:
        conditions.append(Demande.canal == canal)
    if type_seance:
        conditions.append(Demande.type_seance == type_seance)
    if statut:
        conditions.append(Demande.statut == statut)
    if client_id:
        conditions.append(Demande.client_id == client_id)
    if recentes_seulement:
        limite = (date.today() - timedelta(days=JOURS_RECENTS)).isoformat()
        conditions.append(~(Demande.statut.in_(STATUTS_CLOS) & (Demande.date_demande < limite)))
    return conditions


def lister(
    session: Session,
    canal: str | None = None,
    type_seance: str | None = None,
    statut: str | None = None,
    client_id: int | None = None,
    page: int = 1,
    par_page: int = PAR_PAGE,
) -> tuple[list[Demande], int, int]:
    """Retourne (demandes de la page, total, nombre de pages), plus récentes d'abord."""
    conditions = _conditions(canal, type_seance, statut, client_id, False)
    total = session.scalar(select(func.count()).select_from(Demande).where(*conditions))
    pages = max(1, ceil(total / par_page))
    page = min(max(1, page), pages)
    demandes = session.scalars(
        select(Demande).where(*conditions)
        .order_by(Demande.date_demande.desc(), Demande.id.desc())
        .offset((page - 1) * par_page).limit(par_page)
    ).all()
    return list(demandes), total, pages


def pipeline(
    session: Session,
    canal: str | None = None,
    type_seance: str | None = None,
    tout: bool = False,
) -> tuple[dict[str, list[dict]], int]:
    """Demandes réparties par statut (ordre des colonnes) et nombre masqué."""
    conditions = _conditions(canal, type_seance, None, None, not tout)
    lignes = session.execute(
        select(Demande, Client).join(Client, Client.id == Demande.client_id)
        .where(*conditions)
        .order_by(Demande.date_demande.desc(), Demande.id.desc())
    ).all()
    colonnes: dict[str, list[dict]] = {statut: [] for statut in LIBELLES_STATUT}
    for demande, client in lignes:
        colonnes[demande.statut].append({"demande": demande, "client_nom": nom_client(client)})
    masquees = 0
    if not tout:
        toutes = _conditions(canal, type_seance, None, None, False)
        masquees = session.scalar(select(func.count()).select_from(Demande).where(*toutes)) - len(lignes)
    return colonnes, masquees


def obtenir(session: Session, demande_id: int) -> Demande | None:
    return session.get(Demande, demande_id)


def _verifier_client(session: Session, client_id: int) -> None:
    if session.get(Client, client_id) is None:
        raise ClientInexistant()


def _doublon(session: Session, valeurs: dict, sauf_id: int | None = None) -> Demande | None:
    requete = select(Demande).where(
        Demande.client_id == valeurs["client_id"],
        Demande.canal == valeurs["canal"],
        Demande.date_demande == valeurs["date_demande"],
        func.coalesce(Demande.contenu_message, "") == (valeurs.get("contenu_message") or ""),
    )
    if sauf_id is not None:
        requete = requete.where(Demande.id != sauf_id)
    return session.scalars(requete).first()


def _completer_date_reponse(demande: Demande) -> None:
    if demande.statut == "devis_envoye" and not demande.date_reponse:
        demande.date_reponse = _maintenant()


def creer(session: Session, donnees: DemandeCreation) -> Demande:
    _verifier_client(session, donnees.client_id)
    valeurs = donnees.model_dump()
    valeurs["date_demande"] = _iso(donnees.date_demande) or _maintenant()
    valeurs["date_reponse"] = _iso(donnees.date_reponse)
    if (existante := _doublon(session, valeurs)) is not None:
        raise DemandeEnDouble(existante)
    demande = Demande(**valeurs)
    _completer_date_reponse(demande)
    session.add(demande)
    try:
        session.commit()
    except IntegrityError:  # course entre deux appels simultanés du hub
        session.rollback()
        raise DemandeEnDouble(_doublon(session, valeurs))
    session.refresh(demande)
    return demande


def modifier(session: Session, demande: Demande, donnees: DemandeModification) -> Demande:
    valeurs = donnees.model_dump(exclude_unset=True)
    for champ in ("client_id", "canal", "statut", "date_demande"):
        if champ in valeurs and valeurs[champ] is None:
            del valeurs[champ]  # champs obligatoires : « vide » signifie « inchangé »
    if "client_id" in valeurs:
        _verifier_client(session, valeurs["client_id"])
    for champ in ("date_demande", "date_reponse"):
        if champ in valeurs:
            valeurs[champ] = _iso(valeurs[champ])
    futur = {**en_dict(session, demande), **valeurs}
    if (existante := _doublon(session, futur, sauf_id=demande.id)) is not None:
        raise DemandeEnDouble(existante)
    for champ, valeur in valeurs.items():
        setattr(demande, champ, valeur)
    _completer_date_reponse(demande)
    session.commit()
    session.refresh(demande)
    return demande


def changer_statut(session: Session, demande: Demande, statut: str) -> Demande:
    return modifier(session, demande, DemandeModification(statut=statut))


def supprimer(session: Session, demande: Demande) -> None:
    session.execute(update(Seance).where(Seance.demande_id == demande.id).values(demande_id=None))
    session.delete(demande)
    session.commit()


def clients_pour_choix(session: Session) -> list[tuple[int, str]]:
    """Clients proposés dans la liste déroulante du formulaire (ordre alphabétique)."""
    from app.services.client_service import NOM_ANONYME

    clients = session.scalars(
        select(Client).where(Client.nom != NOM_ANONYME)
        .order_by(func.lower(Client.nom), func.lower(Client.prenom), Client.id)
    ).all()
    return [(c.id, " ".join(p for p in (c.nom, c.prenom) if p)) for c in clients]
