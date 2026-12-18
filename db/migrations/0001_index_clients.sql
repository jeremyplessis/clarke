-- F02 : index de recherche et de filtre sur les clients.
CREATE INDEX IF NOT EXISTS idx_clients_nom ON clients(nom COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_clients_prenom ON clients(prenom COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_clients_type ON clients(type);
CREATE INDEX IF NOT EXISTS idx_clients_source ON clients(source);
