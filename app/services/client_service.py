"""Logique métier du référentiel clients (F02).

Partagée par l'API (``/api/v1/clients``, utilisée par le hub) et par l'écran
``/clients`` : une seule implémentation des règles.
"""

from datetime import datetime
from math import ceil

from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from app.models import Client, Demande, Facture, Oeuvre, Seance
from app.schemas import ClientCreation, ClientModification

#: Fiche technique qui reçoit les données rattachées aux clients effacés
#: (factures à conserver légalement) : elle ne porte aucune donnée personnelle
#: et n'apparaît jamais dans la liste.
NOM_ANONYME = "Client effacé (RGPD)"

PAR_PAGE = 25


def _maintenant() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def _valeurs(donnees: ClientCreation | ClientModification, partiel: bool) -> dict:
    valeurs = donnees.model_dump(exclude_unset=partiel)
    if valeurs.get("date_naissance") is not None:
        valeurs["date_naissance"] = valeurs["date_naissance"].isoformat()
    return valeurs


def lister(
    session: Session,
    q: str | None = None,
    type_client: str | None = None,
    source: str | None = None,
    page: int = 1,
    par_page: int = PAR_PAGE,
) -> tuple[list[Client], int, int]:
    """Retourne (clients de la page, total, nombre de pages)."""
    conditions = [Client.nom != NOM_ANONYME]
    if q and q.strip():
        motif = f"%{q.strip()}%"
        conditions.append(or_(Client.nom.ilike(motif), Client.prenom.ilike(motif)))
    if type_client:
        conditions.append(Client.type == type_client)
    if source:
        conditions.append(Client.source == source)
    total = session.scalar(select(func.count()).select_from(Client).where(*conditions))
    pages = max(1, ceil(total / par_page))
    page = min(max(1, page), pages)
    clients = session.scalars(
        select(Client)
        .where(*conditions)
        .order_by(func.lower(Client.nom), func.lower(Client.prenom), Client.id)
        .offset((page - 1) * par_page)
        .limit(par_page)
    ).all()
    return list(clients), total, pages


def obtenir(session: Session, client_id: int) -> Client | None:
    client = session.get(Client, client_id)
    if client is None or client.nom == NOM_ANONYME:
        return None
    return client


def historique(session: Session, client_id: int) -> dict:
    return {
        "demandes": session.scalars(
            select(Demande).where(Demande.client_id == client_id).order_by(Demande.date_demande.desc())
        ).all(),
        "seances": session.scalars(
            select(Seance).where(Seance.client_id == client_id).order_by(Seance.date_seance.desc())
        ).all(),
        "factures": session.scalars(
            select(Facture).where(Facture.client_id == client_id).order_by(Facture.date_emission.desc())
        ).all(),
    }


def creer(session: Session, donnees: ClientCreation) -> Client:
    client = Client(**_valeurs(donnees, partiel=False))
    session.add(client)
    session.commit()
    session.refresh(client)
    return client


def modifier(session: Session, client: Client, donnees: ClientModification) -> Client:
    for champ, valeur in _valeurs(donnees, partiel=True).items():
        if champ in ("nom", "type") and valeur is None:
            continue  # champs obligatoires : une valeur vide ne les efface pas
        setattr(client, champ, valeur)
    client.updated_at = _maintenant()
    session.commit()
    session.refresh(client)
    return client


def nombre_donnees_rattachees(session: Session, client_id: int) -> dict[str, int]:
    compter = lambda modele: session.scalar(  # noqa: E731
        select(func.count()).select_from(modele).where(modele.client_id == client_id)
    )
    return {
        "demandes": compter(Demande),
        "seances": compter(Seance),
        "factures": compter(Facture),
        "oeuvres": compter(Oeuvre),
    }


def _fiche_anonyme(session: Session) -> Client:
    fiche = session.scalar(select(Client).where(Client.nom == NOM_ANONYME))
    if fiche is None:
        fiche = Client(nom=NOM_ANONYME, type="particulier", notes="Fiche technique : données des clients effacés à leur demande.")
        session.add(fiche)
        session.flush()
    return fiche


def effacer(session: Session, client: Client) -> dict[str, int]:
    """Droit à l'effacement : supprime la fiche et anonymise ce qui s'y rattache.

    * demandes : rattachées à la fiche anonyme, message et réponse purgés ;
    * séances : rattachées à la fiche anonyme, lieu purgé ;
    * factures : rattachées à la fiche anonyme, montants conservés — leurs
      écritures comptables restent intactes (obligation de conservation) ;
    * œuvres achetées : l'acheteur est retiré.
    """
    rattachees = nombre_donnees_rattachees(session, client.id)
    if any(rattachees[cle] for cle in ("demandes", "seances", "factures")):
        anonyme_id = _fiche_anonyme(session).id
        session.execute(
            update(Demande).where(Demande.client_id == client.id)
            .values(client_id=anonyme_id, contenu_message=None, reponse_envoyee=None)
        )
        session.execute(
            update(Seance).where(Seance.client_id == client.id).values(client_id=anonyme_id, lieu=None)
        )
        session.execute(update(Facture).where(Facture.client_id == client.id).values(client_id=anonyme_id))
    session.execute(update(Oeuvre).where(Oeuvre.client_id == client.id).values(client_id=None))
    session.delete(client)
    session.commit()
    return rattachees
