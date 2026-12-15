# Design — F04 : Module factures + génération d'écritures automatiques

## Context

F02 livre le référentiel clients. Ce change branche la table `factures` (schéma A.1) et la génération d'écritures dans `ecritures` (comptes `411 | 512 | 6xx | 7xx` déjà posés par F01). Fotostudio reste l'outil de facturation client (PDF, contrat, encaissement) : le cœur métier en enregistre le miroir comptable, alimenté soit manuellement depuis `/factures`, soit par le hub (flow F2 / F10, séquence A.8-2 : `POST /factures` puis `PATCH /factures/{id}/payer`). Références : annexe A.1, A.2, A.3 (écran `/factures`), A.6 (`compta_service.py`, `facture_service.py`), A.8 (séquence 2).

## Goals / Non-Goals

**Goals**
- Miroir fidèle des factures Fotostudio dans le cœur, numéroté sans trou.
- Paiement = transaction unique : statut, date, moyen et écritures (débit `512` / crédit `7xx`) en une opération atomique.
- Idempotence du point de vue du hub : un webhook rejoué ne crée ni double statut ni double écriture.
- Base saine pour F05 (URSSAF, charges) et F06 (KPI) : les écritures portent la période et la catégorie.

**Non-Goals**
- Pas de génération de PDF de facture (Fotostudio s'en charge) ni de collecte de paiement.
- Pas de calcul URSSAF ni de solde de charges (F05).
- Pas de TVA paramétrable complexe : micro-entreprise en franchise de TVA ; les colonnes A.1 sont conservées, remplies à zéro par défaut.

## Decisions

### Numérotation `FAAAA-NNN` générée par le cœur
Le numéro est attribué par le serveur au moment de la création (`facture_service.py`), séquence annuelle stockée en base, incrémentation dans une transaction SQLite (verrou d'écriture) pour éviter tout trou ou doublon en création simultanée. L'année du numéro est l'année de la date d'émission. **Alternative rejetée** : reprendre le numéro Fotostudio comme clé (format non garanti stable, et le calendrier impose une séquence sans trou côté cœur) ; **alternative rejetée** : compteur en mémoire (perdu au redémarrage).

### Écritures au paiement, schéma simplifié débit 512 / crédit 7xx
Conformément au calendrier et à la séquence A.8-2, les écritures sont générées par `PATCH /factures/{id}/payer` : débit compte `512` (banque) et crédit compte `7xx` (produit) pour le montant TTC encaissé, rattachées à la facture (`facture_id`) avec catégorie `banque`/`vente`. Le compte `411` (client) reste réservé aux évolutions (lettrage), non requis par le périmètre v1. **Alternative rejetée** : écritures à l'émission (débit `411`/crédit `7xx`) + lettrage au encaissement (juste en comptabilité mais complexité inutile ici ; réversible sans casser les specs : le comportement observable reste « paiement → écritures »).

### Double paiement : erreur `409 Conflict` + idempotence par `fotostudio_id`
Un `PATCH /payer` sur une facture `payee` retourne `409` avec message explicite, sans écriture. En complément, le hub peut passer un `fotostudio_id` : une facture portant un `fotostudio_id` déjà enregistré est réutilisée au lieu d'être dupliquée (POST idempotent), ce qui rend le webhook Fotostudio rejoué inoffensif — exigence reprise par F10 (« paiement en double → ignoré sans erreur »). **Alternative rejetée** : retour `200` silencieux sur second appel (risque de masquer un vrai bug de double encaissement côté métier).

### Atomicité statut + écritures
Statut, `date_paiement`, `moyen_paiement` et écritures sont écrits dans une seule transaction SQLite : soit tout est enregistré, soit rien. En cas d'échec, la facture reste au statut précédent.

### Écran `/factures` sobre
Liste, filtre par statut, colonne lien Fotostudio (URL construite depuis `fotostudio_id`), action « marquer payée » avec date/moyen. Le statut `en_retard` est calculé à l'affichage (facture `emise` dont l'échéance raisonnable est dépassée) plutôt que stocké — pas de tâche planifiée dans ce change. **Alternative rejetée** : cron de passage automatique à `en_retard` (relevé de complexité, la donnée calculée suffit).

## Risks / Trade-offs

- [Numéro attribué mais création qui échoue = trou potentiel] → Attribution dans la même transaction que l'INSERT de la facture.
- [Écart cœur ↔ Fotostudio (facture payée là-bas, pas ici)] → Le statut du cœur est mis à jour par l'action manuelle ou par le flow F10 ; l'écran affiche le lien Fotostudio pour contrôle visuel rapide.
- [Montants stockés en centimes entiers] → Conventions A.1 (`int`) respectées : tous les montants en centimes d'euro pour éviter tout flottant en compta.

## Migration Plan

1. Déployer en dev ; rejouer les 3 factures réelles de recette (acompte, solde, carte cadeau) — critère de recette Phase 1 du cahier des charges.
2. Aucune donnée migrée (table vide) ; comptes `512`/`7xx` vérifiés présents (F01) et complétés par migration versionnée si besoin.
3. Rollback : retour au tag précédent ; les écritures créées en recette sont des données de test.

## Open Questions

- Aucune.
