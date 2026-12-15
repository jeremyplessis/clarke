# Proposal — F16 : Flows F6 + F7, récap KPI hebdo et rappel chèque

> Change OpenSpec `f16-flows-recap-kpi-rappel-cheque` — Fonctionnalité **F16** du [calendrier d'implémentation](../../../documentation/calendrier-implementation.md), priorités **C** (fiche K) et **S** (fiche D). Clôture de la Phase 3 (tâches planifiées).

## Why

Deux irritants du quotidien subsistent à ce stade du projet. D'une part, le pilotage : les chiffres sont désormais fiables dans le cœur métier (F06) et alimentés tout seuls (F10), mais Cécile doit aller les chercher ; la fiche K demande qu'« on lui dise ce qui ne va pas et comment améliorer les choses », chaque semaine. D'autre part, un risque financier documenté dans la fiche D : « oublier de déposer un chèque » — sans rappel, un chèque encaissé mais non déposé en banque peut se perdre ou périmé. Le hub (F07/F10), l'agent IA interchangeable (F08) et le module KPI (F06) sont en place : il ne reste qu'à brancher les flows F6 et F7 du cahier des charges ([annexe A.4](../../../documentation/cahier-des-charges.md)).

## What Changes

- Nouveau flow Activepieces **F6 `recap-kpi-hebdo`** : cron **lundi 8h** → lecture du tableau de bord KPI du mois en cours → l'**agent IA** (prompt versionné `agent-ia/prompts/recap-kpi.md`, annexe A.5) génère un récap + alertes avec **1 action concrète suggérée** → mail à Cécile.
- **Alerte prioritaire** dans le récap quand le chiffre d'affaires du mois est en baisse de plus de 20 % par rapport au mois précédent.
- Nouveau flow Activepieces **F7 `rappel-cheque`** : cron **quotidien 10h** → factures payées par **chèque** (moyen `cheque`) non déposées en banque depuis **plus de 7 jours** → alerte à Cécile (application + mail).
- Possibilité de marquer un chèque comme déposé pour faire cesser les rappels.

## Capabilities

### New Capabilities

- `recap-kpi-hebdo` : récapitulatif hebdomadaire des KPI envoyé chaque lundi par mail, généré par l'agent IA avec alertes — dont une alerte prioritaire en cas de baisse de CA supérieure à 20 % — et une action concrète suggérée.
- `rappel-cheque` : détection quotidienne des paiements par chèque non déposés en banque depuis plus de 7 jours et alerte de Cécile jusqu'à dépôt effectif.

### Modified Capabilities

- Aucune.

## Impact

- **Nouveau code** : flows F6 et F7 exportés dans `hub/flows/`, prompt `agent-ia/prompts/recap-kpi.md` versionné, endpoint de sélection des chèques non déposés + marqueur de dépôt dans le cœur métier.
- **Dépendances** : F06 (module KPI et `GET /kpi/dashboard`), F10 (écritures alimentées automatiquement par les paiements Fotostudio) et F08 (agent IA interchangeable) — matrice de dépendances du calendrier.
- **Systèmes externes** : aucun — les deux flows ne lisent que le cœur métier et envoient des mails via le connecteur existant ; Fotostudio et le site WordPress ne sont pas modifiés.
- **Impact aval** : F17 (recette globale) rejouera les cas de tests des deux flows ; le récap hebdo est aussi un livrable de pilotage attendu par Cécile chaque lundi.
