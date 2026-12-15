# Tasks — F17 : Recette globale + ajustements

## 1. État de référence de performance

- [ ] 1.1 Écrire un script de mesure rejouable (appels HTTP chronométrés sur l'ensemble des endpoints usuels : lecture et écriture clients/demandes/factures/KPI/œuvres, chargement du tableau de bord) avec exécution en passes multiples et médiane — vérification : le script s'exécute sur l'environnement de recette et produit un rapport de temps de réponse par endpoint
- [ ] 1.2 Charger l'environnement de recette avec la copie anonymisée de la prod (volumétrie représentative) et exécuter la mesure de référence — vérification : rapport de référence consigné, seuils API < 500 ms et dashboard < 2 s évalués avant rodage, écarts listés
- [ ] 1.3 Corriger les écarts de l'état de référence (index SQLite, requêtes KPI, requêtes lentes) le cas échéant — vérification : nouvelle exécution du script de mesure passe tous les seuils

## 2. Rejeu global des cas de tests F01–F16

- [ ] 2.1 Compiler la liste consolidée des cas de tests F01–F16 depuis les recettes de chaque phase (données de test, résultat attendu) dans le cahier de recette — vérification : chaque cas de test F01–F16 y figure avec son résultat attendu
- [ ] 2.2 Rejouer sur la recette l'ensemble des cas de tests F01–F16 (socle, clients, demandes, factures/compta, URSSAF, KPI, hub, agent, flows F1–F7, tableau de bord, œuvres) — vérification : chaque cas est consigné « passé » ou « échec » avec son résultat obtenu
- [ ] 2.3 Corriger les écarts détectés au rejeu et rejouer les cas concernés — vérification : 100 % des cas de tests F01–F16 passés sur la recette

## 3. Rodage de 4 semaines sur la prod

- [ ] 3.1 Déployer la version complète en production et rejouer les cas de tests critiques (facture → écritures, demande site → Fotostudio + suivi, planning hebdo, récap KPI) en prod — vérification : les cas critiques passent en prod, consignés dans le cahier de recette
- [ ] 3.2 Rédiger la checklist de non-régression en 10 points (Fotostudio OK, site WordPress OK, formulaire OK, mails OK, notifications iPhone OK, flows exécutés, sauvegarde nocturne présente, restauration d'une sauvegarde OK, KPI du jour cohérents, accès API sécurisé) — vérification : checklist datée remplie chaque semaine de rodage dans le cahier de recette
- [ ] 3.3 Tenir les 4 semaines de rodage avec point d'étape hebdomadaire : rejeu de la checklist, consignation des retours de Cécile, arbitrage bug/optimisation vs évolution future — vérification : 4 checklists hebdomadaires complétées, retours classés (bloquant / non-bloquant / évolution future)
- [ ] 3.4 Livrer les lots de correctifs hebdomadaires (recette puis prod), un rejeu des tests impactés après chaque lot — vérification : chaque lot a ses tests impactés repassés et le manuel utilisateur mis à jour si un comportement visible change

## 4. Manuel utilisateur

- [ ] 4.1 Rédiger le manuel utilisateur en Markdown (`docs/manuel-utilisateur.md`) couvrant chaque écran et parcours quotidien (clients, demandes, factures, compta, URSSAF, KPI, œuvres, tableau de bord, planning, alertes) — vérification : chaque écran réel du cœur métier a sa section, à jour avec la version livrée
- [ ] 4.2 Générer la version HTML du manuel et la rendre consultable sans outil technique — vérification : ouverture du HTML dans un navigateur affiche le manuel complet

## 5. Documentation technique

- [ ] 5.1 Rédiger la documentation technique en Markdown (`docs/documentation-technique.md`) : architecture du SI (cœur, hub, agent, Fotostudio, site), schéma de la base, procédures de déploiement, de sauvegarde et de restauration, environnements (annexe A.7) — vérification : le schéma documenté correspond exactement aux tables/colonnes de la base de prod (comparaison automatique sans écart)
- [ ] 5.2 Faire exécuter la procédure de restauration par une personne tierce (Jérémy) en suivant uniquement la documentation — vérification : base restaurée fonctionnelle, application démarre dessus, sans aide extérieure
- [ ] 5.3 Générer la version HTML de la documentation technique — vérification : le HTML s'ouvre dans un navigateur et contient toutes les procédures

## 6. Documentation des prompts et outils de l'agent IA

- [ ] 6.1 Rédiger la documentation des prompts (`agent-ia/prompts/` + `docs/`) : chaque prompt (réponse demande, récap KPI, planning hebdo, relance 1 an, brouillons de réponses, rappel chèque) avec son rôle, son flow d'origine et ses paramètres — vérification : l'inventaire couvre 100 % des prompts réellement utilisés par les flows F09–F16
- [ ] 6.2 Rédiger la documentation des outils MCP exposés par le cœur métier (objet, entrées, sorties, erreurs possibles) et la procédure de remplacement du fournisseur IA par configuration seule — vérification : un changement de fournisseur testé (config uniquement) laisse les prompts et définitions d'outils inchangés et fonctionnels

## 7. Clôture de la recette

- [ ] 7.1 Consolider le cahier de recette complet (résultats des phases F01–F16, rejeu global, checklist de non-régression des 4 semaines, écarts et correctifs, distinction bloquants/non-bloquants) — vérification : le cahier est complet, versionné dans le dépôt
- [ ] 7.2 Exécuter une dernière mesure de performance après les correctifs du rodage (recette + prod) — vérification : tous les seuils tenus (API < 500 ms, dashboard < 2 s) dans le rapport final joint au cahier
- [ ] 7.3 Faire signer le cahier de recette par Cécile (mention datée + PDF signé archivé dans le dépôt) — vérification : le cahier signé est présent et consultable

## Workflow follow-up

- Fournir à Cécile les cas de tests F17 (mesure de performance : API < 500 ms sur endpoints usuels, dashboard < 2 s sur Mac et iPhone, période sans données servie < 500 ms ; checklist de non-régression en 10 points ; rejeu des cas de tests F01–F16) avec données de test et résultat attendu.
- 4 semaines de rodage menées avec Cécile (points d'étape hebdomadaires, ajustements livrés).
- Recette signée par Cécile (cahier de recette archivé — critère de clôture du projet).
- `openspec archive change f17-recette-globale`.
- Commit `feat: F17 recette globale + ajustements (@F17)`.
