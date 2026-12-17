# Design — F05 : Module comptabilité : calcul URSSAF + charges

## Context

F04 génère les écritures (débit `512` / crédit `7xx`) à chaque paiement : la matière comptable existe dans la table `ecritures`. Ce change exploite cette matière pour répondre à la fiche H (déclaration URSSAF trimestrielle, calcul manuel actuel sur Excel) et prolonge la fiche D (charges à mettre de côté, aujourd'hui dans l'onglet « cotisations » de l'Excel). Cécile déclare en « Prestations artisanales » sur le site URSSAF (fiche H) — la déclaration reste manuelle, le montant calculé est fourni. Références : annexe A.2 (`GET /compta/ecritures`, `GET /compta/urssaf`), A.3 (écran `/compta`), A.6 (`compta_service.py`).

## Goals / Non-Goals

**Goals**
- Montant URSSAF calculé depuis les encaissements réels du trimestre, vérifiable ligne à ligne par Cécile (recette = comparaison avec son calcul manuel sur T3 2026).
- Charges à mettre de côté visibles en continu sur `/compta`.
- Écritures filtrables + export CSV (poste « sauvegarde des données » des questions transverses : Cécile doit pouvoir repartir avec ses données).
- Taux paramétrables en configuration — ils évoluent (réformes, exonérations début d'activité).

**Non-Goals**
- Pas de déclaration URSSAF automatisée (le site est peu ergonomique et parfois inaccessible — fiche H ; une alerte + le montant suffisent, amélioration possible post-v1).
- Pas de comptabilité générale complète (bilan, lettrage `411`), pas de gestion des achats/charges saisies à la main (saisie manuelle d'écritures hors périmètre de ce change).
- Pas de connexion à Fotostudio (flow F10 s'en charge).

## Decisions

### Base de calcul : encaissements (écritures crédit `7xx`)
Le montant à déclarer se calcule sur le chiffre d'affaires **encaissé** du trimestre (micro-entreprise : URSSAF sur les recettes réelles, pas sur les facturations). Source : écritures de catégorie `vente` créditant les comptes `7xx` sur la période, c'est-à-dire exactement ce que F04 écrit à chaque paiement. **Alternative rejetée** : calcul depuis la table `factures` (écart si facture émise non payée dans le trimestre).

### Taux en configuration, pas en base
Taux URSSAF et pourcentage de charges à mettre de côté sont des paramètres applicatifs (fichier de configuration / variables d'environnement, documentés avec la valeur par défaut du régime micro « prestations artisanales »). Le changement de taux ne nécessite ni migration ni redéploiement lourd. La valeur exacte est validée avec Cécile/Jérémy à l'implémentation à partir de ses déclarations passées. **Alternative rejetée** : taux codé en dur (une réforme ou une exonération imposerait une correction de code) ; **alternative rejetée** : table de paramètres en base avec écran de réglage (surdimensionné pour deux taux, l'écran `/settings` viendra plus tard si besoin).

### Détail par catégorie depuis le type de facture
Le détail vérifiable par Cécile reprend le type de facture d'origine (`acompte | solde | produit | carte_cadeau | oeuvre`) : chaque écriture `vente` est rattachée à sa facture (`facture_id`, posé par F04), donc le regroupement est direct. **Alternative rejetée** : catégories comptables distinctes par type (aucune exigence du CdC).

### Trimestre au format `AAAA-Tn`
Validé en entrée (`422` sinon) ; le trimestre est converti en bornes de dates en France. L'export CSV suit les filtres actifs de l'écran (RFC 4180, virgules échappées, `UTF-8` avec BOM pour ouverture directe dans Numbers/Excel).

## Risks / Trade-offs

- [Taux URSSAF erroné = mauvaise déclaration] → Paramètre documenté, valeur vérifiée contre le calcul manuel de Cécile sur T3 2026 (critère de recette Phase 1) ; test automatisé avec un taux factice pour valider la mécanique.
- [Écritures manquantes (paiement non enregistré dans clarke) fausse le calcul] → Le montant reste un calcul à partir du référentiel écritures, source de vérité de clarke ; l'écran `/factures` (F04) permet de repérer les factures émises non payées.
- [Réforme du régime micro-entreprise] → Taux en configuration, recalcul immédiat sur toute période passée (calcul à la demande, rien n'est figé en base).

## Migration Plan

1. Déployer en dev avec les écritures de recette F04 ; rejouer le trimestre passé de Cécile (T3 2026) et comparer au calcul manuel — critère de recette Phase 1.
2. Aucune migration de schéma ; paramètres ajoutés à la configuration de l'application.
3. Rollback : retour au tag précédent ; aucun état persistant nouveau.

## Open Questions

- Valeurs exactes du taux URSSAF applicable et du pourcentage de charges à mettre de côté : à confirmer avec Cécile à l'implémentation (paramètres de configuration, sans impact sur les specs ni les tâches).
