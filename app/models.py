"""Modèles SQLAlchemy alignés sur le schéma de référence (annexe A.1).

Le schéma fait foi dans ``db/schema.sql`` (contraintes CHECK comprises) ; ces
modèles en sont le reflet côté Python pour les modules F02 et suivants.
Montants en centimes d'euro, dates en texte ISO 8601.
"""

from sqlalchemy import FetchedValue, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Client(Base):
    __tablename__ = "clients"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nom: Mapped[str] = mapped_column(String, nullable=False)
    prenom: Mapped[str | None] = mapped_column(String)
    email: Mapped[str | None] = mapped_column(String)
    telephone: Mapped[str | None] = mapped_column(String)
    type: Mapped[str] = mapped_column(String, default="particulier")
    source: Mapped[str | None] = mapped_column(String)
    date_naissance: Mapped[str | None] = mapped_column(String)
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())
    updated_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Demande(Base):
    __tablename__ = "demandes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    canal: Mapped[str] = mapped_column(String, nullable=False)
    type_seance: Mapped[str | None] = mapped_column(String)
    statut: Mapped[str] = mapped_column(String, default="recue")
    contenu_message: Mapped[str | None] = mapped_column(Text)
    date_demande: Mapped[str] = mapped_column(String, nullable=False)
    date_reponse: Mapped[str | None] = mapped_column(String)
    reponse_envoyee: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Seance(Base):
    __tablename__ = "seances"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    demande_id: Mapped[int | None] = mapped_column(ForeignKey("demandes.id"))
    type: Mapped[str] = mapped_column(String, nullable=False)
    date_seance: Mapped[str | None] = mapped_column(String)
    lieu: Mapped[str | None] = mapped_column(String)
    statut: Mapped[str] = mapped_column(String, default="planifiee")
    prix_ht: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Facture(Base):
    __tablename__ = "factures"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    seance_id: Mapped[int | None] = mapped_column(ForeignKey("seances.id"))
    numero: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    date_emission: Mapped[str] = mapped_column(String, nullable=False)
    montant_ht: Mapped[int] = mapped_column(Integer, default=0)
    montant_tva: Mapped[int] = mapped_column(Integer, default=0)
    montant_ttc: Mapped[int] = mapped_column(Integer, default=0)
    statut: Mapped[str] = mapped_column(String, default="emise")
    moyen_paiement: Mapped[str | None] = mapped_column(String)
    date_paiement: Mapped[str | None] = mapped_column(String)
    fotostudio_id: Mapped[str | None] = mapped_column(String, unique=True)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Compte(Base):
    __tablename__ = "comptes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    libelle: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)


class Ecriture(Base):
    __tablename__ = "ecritures"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    facture_id: Mapped[int | None] = mapped_column(ForeignKey("factures.id"))
    compte_id: Mapped[int] = mapped_column(ForeignKey("comptes.id"), nullable=False)
    date: Mapped[str] = mapped_column(String, nullable=False)
    libelle: Mapped[str] = mapped_column(String, nullable=False)
    debit: Mapped[int] = mapped_column(Integer, default=0)
    credit: Mapped[int] = mapped_column(Integer, default=0)
    categorie: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Oeuvre(Base):
    __tablename__ = "oeuvres"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int | None] = mapped_column(ForeignKey("clients.id"))
    titre: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    prix_ht: Mapped[int | None] = mapped_column(Integer)
    statut: Mapped[str] = mapped_column(String, default="disponible")
    date_creation: Mapped[str | None] = mapped_column(String)
    technique: Mapped[str | None] = mapped_column(String)


class Kpi(Base):
    __tablename__ = "kpis"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    periode: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    nb_demandes: Mapped[int] = mapped_column(Integer, default=0)
    nb_seances: Mapped[int] = mapped_column(Integer, default=0)
    ca_ht: Mapped[int] = mapped_column(Integer, default=0)
    nb_nouveaux_clients: Mapped[int] = mapped_column(Integer, default=0)
    taux_conversion: Mapped[float] = mapped_column(Float, default=0)
    calcule_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())


class Utilisateur(Base):
    """Table technique d'authentification (hors schéma métier A.1)."""

    __tablename__ = "utilisateurs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    identifiant: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    mot_de_passe_hash: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[str | None] = mapped_column(String, server_default=FetchedValue())
