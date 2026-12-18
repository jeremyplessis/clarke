-- Schéma de référence de la base Clarke (cahier des charges, annexe A.1).
--
-- Ce fichier est la photographie complète du schéma : il est appliqué tel
-- quel sur une base neuve. Les évolutions ultérieures passent par des scripts
-- numérotés dans db/migrations/ (voir db/migrations/README.md), et ce fichier
-- est tenu à jour en parallèle.
--
-- Conventions :
--   * les montants sont des entiers en centimes d'euro (12,50 € -> 1250) ;
--   * les dates/heures sont stockées en texte ISO 8601 (AAAA-MM-JJ[THH:MM:SS]) ;
--   * les valeurs autorisées des colonnes type/statut/canal/catégorie sont
--     contrôlées par des contraintes CHECK.

PRAGMA foreign_keys = ON;

-- 1. Clients
CREATE TABLE IF NOT EXISTS clients (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    nom             TEXT NOT NULL,
    prenom          TEXT,
    email           TEXT,
    telephone       TEXT,
    type            TEXT NOT NULL DEFAULT 'particulier'
                    CHECK (type IN ('particulier', 'galerie', 'collectivite')),
    source          TEXT
                    CHECK (source IS NULL OR source IN ('site', 'instagram', 'whatsapp', 'bouche-a-oreille')),
    date_naissance  TEXT,
    notes           TEXT,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now')),
    updated_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- 2. Demandes
CREATE TABLE IF NOT EXISTS demandes (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id        INTEGER NOT NULL REFERENCES clients(id) ON DELETE RESTRICT,
    canal            TEXT NOT NULL
                     CHECK (canal IN ('formulaire', 'instagram', 'whatsapp', 'telephone')),
    type_seance      TEXT
                     CHECK (type_seance IS NULL OR type_seance IN ('famille', 'naissance', 'grossesse', 'mariage', 'identite', 'oeuvre')),
    statut           TEXT NOT NULL DEFAULT 'recue'
                     CHECK (statut IN ('recue', 'qualifiee', 'devis_envoye', 'acceptee', 'refusee')),
    contenu_message  TEXT,
    date_demande     TEXT NOT NULL,
    date_reponse     TEXT,
    reponse_envoyee  TEXT,
    created_at       TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- 3. Séances
CREATE TABLE IF NOT EXISTS seances (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id    INTEGER NOT NULL REFERENCES clients(id) ON DELETE RESTRICT,
    demande_id   INTEGER REFERENCES demandes(id) ON DELETE SET NULL,
    type         TEXT NOT NULL
                 CHECK (type IN ('famille', 'naissance', 'grossesse', 'mariage', 'identite', 'expo')),
    date_seance  TEXT,
    lieu         TEXT,
    statut       TEXT NOT NULL DEFAULT 'planifiee'
                 CHECK (statut IN ('planifiee', 'realisee', 'annulee')),
    prix_ht      INTEGER CHECK (prix_ht IS NULL OR prix_ht >= 0),
    created_at   TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- 4. Factures
CREATE TABLE IF NOT EXISTS factures (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id       INTEGER NOT NULL REFERENCES clients(id) ON DELETE RESTRICT,
    seance_id       INTEGER REFERENCES seances(id) ON DELETE SET NULL,
    numero          TEXT NOT NULL UNIQUE,
    type            TEXT NOT NULL
                    CHECK (type IN ('acompte', 'solde', 'produit', 'carte_cadeau', 'oeuvre')),
    date_emission   TEXT NOT NULL,
    montant_ht      INTEGER NOT NULL DEFAULT 0,
    montant_tva     INTEGER NOT NULL DEFAULT 0,
    montant_ttc     INTEGER NOT NULL DEFAULT 0,
    statut          TEXT NOT NULL DEFAULT 'emise'
                    CHECK (statut IN ('emise', 'payee', 'en_retard', 'annulee')),
    moyen_paiement  TEXT
                    CHECK (moyen_paiement IS NULL OR moyen_paiement IN ('virement', 'cheque', 'especes', 'cb')),
    date_paiement   TEXT,
    fotostudio_id   TEXT UNIQUE,
    created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- 5. Comptes (plan de comptes simplifié)
CREATE TABLE IF NOT EXISTS comptes (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    code     TEXT NOT NULL UNIQUE,
    libelle  TEXT NOT NULL,
    type     TEXT NOT NULL
             CHECK (type IN ('client', 'banque', 'charge', 'produit'))
);

-- 6. Écritures comptables
CREATE TABLE IF NOT EXISTS ecritures (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    facture_id  INTEGER REFERENCES factures(id) ON DELETE RESTRICT,
    compte_id   INTEGER NOT NULL REFERENCES comptes(id) ON DELETE RESTRICT,
    date        TEXT NOT NULL,
    libelle     TEXT NOT NULL,
    debit       INTEGER NOT NULL DEFAULT 0 CHECK (debit >= 0),
    credit      INTEGER NOT NULL DEFAULT 0 CHECK (credit >= 0),
    categorie   TEXT NOT NULL
                CHECK (categorie IN ('vente', 'achat', 'charge', 'banque')),
    created_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- 7. Œuvres (photographie artistique)
CREATE TABLE IF NOT EXISTS oeuvres (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id      INTEGER REFERENCES clients(id) ON DELETE RESTRICT,
    titre          TEXT NOT NULL,
    description    TEXT,
    prix_ht        INTEGER CHECK (prix_ht IS NULL OR prix_ht >= 0),
    statut         TEXT NOT NULL DEFAULT 'disponible'
                   CHECK (statut IN ('disponible', 'reservee', 'vendue')),
    date_creation  TEXT,
    technique      TEXT
                   CHECK (technique IS NULL OR technique IN ('tirage', 'toile', 'numerique'))
);

-- 8. KPI (agrégats mensuels)
CREATE TABLE IF NOT EXISTS kpis (
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    periode              TEXT NOT NULL UNIQUE,  -- AAAA-MM
    nb_demandes          INTEGER NOT NULL DEFAULT 0,
    nb_seances           INTEGER NOT NULL DEFAULT 0,
    ca_ht                INTEGER NOT NULL DEFAULT 0,
    nb_nouveaux_clients  INTEGER NOT NULL DEFAULT 0,
    taux_conversion      REAL NOT NULL DEFAULT 0,
    calcule_at           TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

-- Table technique (hors schéma métier A.1) : comptes de connexion à Clarke.
-- Seul le hash bcrypt du mot de passe est conservé, jamais le mot de passe.
CREATE TABLE IF NOT EXISTS utilisateurs (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    identifiant    TEXT NOT NULL UNIQUE,
    mot_de_passe_hash TEXT NOT NULL,
    created_at     TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_clients_nom ON clients(nom COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_clients_prenom ON clients(prenom COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_clients_type ON clients(type);
CREATE INDEX IF NOT EXISTS idx_clients_source ON clients(source);
CREATE INDEX IF NOT EXISTS idx_demandes_client ON demandes(client_id);
CREATE UNIQUE INDEX IF NOT EXISTS ux_demandes_metier
    ON demandes(client_id, canal, date_demande, COALESCE(contenu_message, ''));
CREATE INDEX IF NOT EXISTS idx_demandes_statut ON demandes(statut);
CREATE INDEX IF NOT EXISTS idx_demandes_canal ON demandes(canal);
CREATE INDEX IF NOT EXISTS idx_demandes_type ON demandes(type_seance);
CREATE INDEX IF NOT EXISTS idx_seances_client ON seances(client_id);
CREATE INDEX IF NOT EXISTS idx_factures_client ON factures(client_id);
CREATE INDEX IF NOT EXISTS idx_ecritures_facture ON ecritures(facture_id);
CREATE INDEX IF NOT EXISTS idx_ecritures_compte ON ecritures(compte_id);
