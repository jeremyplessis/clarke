"""Schémas Pydantic de validation de l'API.

Les valeurs autorisées reprennent les contraintes du schéma A.1
(``db/schema.sql``) : une valeur hors liste est rejetée en ``422`` avant
même d'atteindre la base.
"""

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

TypeClient = Literal["particulier", "galerie", "collectivite"]
SourceClient = Literal["site", "instagram", "whatsapp", "bouche-a-oreille"]

LIBELLES_TYPE: dict[str, str] = {
    "particulier": "Particulier",
    "galerie": "Galerie",
    "collectivite": "Collectivité",
}
LIBELLES_SOURCE: dict[str, str] = {
    "site": "Site Internet",
    "instagram": "Instagram",
    "whatsapp": "WhatsApp",
    "bouche-a-oreille": "Bouche-à-oreille",
}


def _texte_ou_rien(valeur):
    """Les champs texte vides (formulaires) sont traités comme absents."""
    if isinstance(valeur, str):
        valeur = valeur.strip()
        return valeur or None
    return valeur


class _ChampsClient(BaseModel):
    model_config = ConfigDict(extra="forbid")

    prenom: str | None = Field(default=None, max_length=100)
    email: EmailStr | None = None
    telephone: str | None = Field(default=None, max_length=30)
    source: SourceClient | None = None
    date_naissance: date | None = None
    notes: str | None = Field(default=None, max_length=5000)

    @field_validator("prenom", "email", "telephone", "source", "date_naissance", "notes", mode="before")
    @classmethod
    def _vide_vers_none(cls, valeur):
        return _texte_ou_rien(valeur)


class ClientCreation(_ChampsClient):
    nom: str = Field(min_length=1, max_length=100)
    type: TypeClient = "particulier"

    @field_validator("nom", mode="before")
    @classmethod
    def _nom_nettoye(cls, valeur):
        return valeur.strip() if isinstance(valeur, str) else valeur


class ClientModification(_ChampsClient):
    """Modification partielle : seuls les champs fournis sont modifiés."""

    nom: str | None = Field(default=None, min_length=1, max_length=100)
    type: TypeClient | None = None

    @field_validator("nom", "type", mode="before")
    @classmethod
    def _nom_ou_type_vide(cls, valeur):
        return _texte_ou_rien(valeur)


class Client(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    prenom: str | None
    email: str | None
    telephone: str | None
    type: str
    source: str | None
    date_naissance: str | None
    notes: str | None
    created_at: str | None
    updated_at: str | None


class DemandeResume(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    canal: str
    type_seance: str | None
    statut: str
    date_demande: str


class SeanceResume(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    type: str
    date_seance: str | None
    statut: str


class FactureResume(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    numero: str
    type: str
    date_emission: str
    montant_ttc: int
    statut: str


class ClientDetail(Client):
    demandes: list[DemandeResume] = []
    seances: list[SeanceResume] = []
    factures: list[FactureResume] = []


class PageClients(BaseModel):
    elements: list[Client]
    total: int
    page: int
    pages: int
    par_page: int


# --- Demandes (F03) -----------------------------------------------------------

CanalDemande = Literal["formulaire", "instagram", "whatsapp", "telephone"]
TypeSeance = Literal["famille", "naissance", "grossesse", "mariage", "identite", "oeuvre"]
StatutDemande = Literal["recue", "qualifiee", "devis_envoye", "acceptee", "refusee"]

LIBELLES_CANAL: dict[str, str] = {
    "formulaire": "Formulaire du site",
    "instagram": "Instagram",
    "whatsapp": "WhatsApp",
    "telephone": "Téléphone",
}
LIBELLES_TYPE_SEANCE: dict[str, str] = {
    "famille": "Famille",
    "naissance": "Naissance",
    "grossesse": "Grossesse",
    "mariage": "Mariage",
    "identite": "Photo d'identité",
    "oeuvre": "Œuvre",
}
#: L'ordre du dictionnaire est celui des colonnes du pipeline.
LIBELLES_STATUT: dict[str, str] = {
    "recue": "Reçue",
    "qualifiee": "Qualifiée",
    "devis_envoye": "Devis envoyé",
    "acceptee": "Acceptée",
    "refusee": "Refusée",
}


class _ChampsDemande(BaseModel):
    model_config = ConfigDict(extra="forbid")

    type_seance: TypeSeance | None = None
    contenu_message: str | None = Field(default=None, max_length=20000)
    reponse_envoyee: str | None = Field(default=None, max_length=20000)
    date_reponse: date | datetime | None = None

    @field_validator("type_seance", "contenu_message", "reponse_envoyee", "date_reponse", mode="before")
    @classmethod
    def _vide_vers_none(cls, valeur):
        return _texte_ou_rien(valeur)


class DemandeCreation(_ChampsDemande):
    client_id: int
    canal: CanalDemande
    statut: StatutDemande = "recue"
    date_demande: date | datetime | None = None

    @field_validator("date_demande", mode="before")
    @classmethod
    def _date_vide(cls, valeur):
        return _texte_ou_rien(valeur)


class DemandeModification(_ChampsDemande):
    """Modification partielle : seuls les champs fournis sont modifiés."""

    client_id: int | None = None
    canal: CanalDemande | None = None
    statut: StatutDemande | None = None
    date_demande: date | datetime | None = None

    @field_validator("client_id", "canal", "statut", "date_demande", mode="before")
    @classmethod
    def _vide_vers_none_bis(cls, valeur):
        return _texte_ou_rien(valeur)


class Demande(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    client_nom: str
    canal: str
    type_seance: str | None
    statut: str
    contenu_message: str | None
    date_demande: str
    date_reponse: str | None
    reponse_envoyee: str | None
    created_at: str | None


class PageDemandes(BaseModel):
    elements: list[Demande]
    total: int
    page: int
    pages: int
    par_page: int
