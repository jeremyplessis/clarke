# Design — F12 : Module œuvres (photographie artistique)

## Context

La table `oeuvres` existe depuis F01 (schéma A.1) mais aucun module ne l'exploite. Les modules clients (F02) et factures avec écritures automatiques (F04) fournissent tout le nécessaire pour rattacher une vente d'œuvre à un acheteur et à la comptabilité. La vente reste aujourd'hui non tracée et la compta artiste repose sur un Excel cassé (fiche J). Références : annexe A.2 (`POST /oeuvres`), A.3 (écran `/oeuvres`), A.1 (champs de la table).

## Goals / Non-Goals

**Goals**
- CRUD œuvres + écran `/oeuvres` cohérent avec les écrans existants du cœur.
- Une vente d'œuvre = une facture type « oeuvre » (numérotation F04) + écritures via le paiement, sans ressaisie.
- Traçabilité : une œuvre vendue ne disparaît pas (suppression refusée), l'historique alimente la compta artiste.

**Non-Goals**
- Pas de galerie d'images des œuvres en v1 (champs texte uniquement ; le stockage d'images est un sujet « migration C→B »).
- Pas de veille automatique des opportunités d'exposition ni d'envoi de candidatures (hors périmètre v1, fiche J).
- Pas de remplacement de la facturation Fotostudio : le cœur trace la vente pour la compta artiste ; Fotostudio reste maître des factures émises pour les clients.

## Decisions

### Réutilisation du service factures de F04
La vente crée une facture standard de type `oeuvre` via le service existant (numérotation séquentielle `FAAAA-NNN`, statuts, `PATCH /factures/{id}/payer`). Les écritures et la MAJ KPI proviennent du mécanisme de F04 — zéro logique comptable nouvelle. **Alternative rejetée** : type d'écriture spécifique « artiste » (le cahier des charges ne prévoit qu'un compte produit 7xx standard ; le calcul URSSAF de F05 agrège par catégorie `vente`).

### Vente = transaction œuvre + facture, acheteur obligatoire
Marquer vendue exige un `client_id` existant (acheteur — galerie, collectivité ou particulier, type de client déjà prévu en F02) et déclenche dans la même opération : passage au statut `vendue`, création de la facture. Sans acheteur : refus (même règle que « demande sans client » en F03). **Alternative rejetée** : vente sans facture puis facture manuelle (rouvre la double saisie que le projet supprime).

### Suppression conditionnelle
Une œuvre non vendue peut être supprimée (erreur de saisie, sortie du catalogue) ; une œuvre vendue non (traçabilité comptable). **Alternative rejetée** : suppression soft systématique (complexité inutile à ce volume).

### Écran aligné sur les existants
Liste filtrable par statut, actions « ajouter œuvre » / « marquer réservee » / « marquer vendue », export au même format que l'export CSV compta (F05). Responsive, même gabarit que `/clients` et `/factures`.

## Risks / Trade-offs

- [Prix affiché à l'œuvre divergent de la facture réelle Fotostudio (remise, négociation)] → Le prix HT saisi à la création est repris par défaut dans la facture ; possibilité de modifier le montant à la vente ; l'écart éventuel reste visible dans la compta.
- [Double facturation si Cécile facture aussi dans Fotostudio] → Convention documentée : le cœur trace la vente artiste, Fotostudio peut émettre la facture client ; le rapprochement se fait sur le numéro de facture noté dans les deux outils ; risque accepté (volume faible, priorité W).
- [Périmètre « veille expositions » tentant en cours de route] → Explicitement hors périmètre v1 (cahier des charges) ; note d'amélioration documentée.

## Migration Plan

1. Développer le module en dev (CRUD + écran), tester la vente de bout en bout en recette avec une vente fictive.
2. Saisir le catalogue réel d'œuvres disponibles au moment de la mise en prod (saisie manuelle unique).
3. Les ventes passées de l'Excel artiste ne sont pas reprises en v1 (l'Excel reste archives) ; seules les ventes nouvelles sont tracées.
4. Rollback : le module est additif ; le désactiver n'impacte ni les clients ni la compta existante.
