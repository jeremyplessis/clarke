-- F03 : anti-doublon des demandes (un webhook rejoué par le hub ne crée pas
-- de seconde demande) et index des filtres du pipeline.
CREATE UNIQUE INDEX IF NOT EXISTS ux_demandes_metier
    ON demandes(client_id, canal, date_demande, COALESCE(contenu_message, ''));
CREATE INDEX IF NOT EXISTS idx_demandes_statut ON demandes(statut);
CREATE INDEX IF NOT EXISTS idx_demandes_canal ON demandes(canal);
CREATE INDEX IF NOT EXISTS idx_demandes_type ON demandes(type_seance);
