# Spec Delta — `tableau-de-bord`

## Purpose
Le tableau de bord est l'écran d'accueil du cœur métier : il réunit en un seul endroit les chiffres du mois, ce qui demande une action aujourd'hui, et les rendez-vous à venir. Il supprime la consultation éparpillée entre Excel, KPI et Fotostudio qui caractérise le pilotage actuel.

## ADDED Requirements

### Requirement: Affichage des KPI du mois
Le tableau de bord SHALL afficher, pour le mois en cours, les indicateurs issus du module KPI : chiffre d'affaires, nombre de demandes, taux de conversion, avec comparaison à l'année précédente lorsque disponible.

#### Scenario: KPI du mois visibles
- **GIVEN** des factures payées et des demandes enregistrées dans le mois en cours
- **WHEN** Cécile ouvre le tableau de bord
- **THEN** les indicateurs du mois s'affichent avec des valeurs conformes aux données du module KPI

#### Scenario: Mois sans données
- **WHEN** le mois en cours ne contient aucune donnée
- **THEN** le tableau de bord s'affiche proprement avec des valeurs à zéro ou un état vide lisible, sans erreur

### Requirement: Alertes du jour cliquables
Le tableau de bord SHALL afficher les alertes du jour (éléments nécessitant une action : factures en retard, chèques à déposer, demandes sans réponse prolongée…) et chaque alerte MUST être cliquable vers le détail de l'élément concerné.

#### Scenario: Alerte affichée et détaillée
- **GIVEN** au moins une situation générant une alerte (par exemple une facture en statut « en_retard »)
- **WHEN** Cécile consulte le tableau de bord puis clique sur l'alerte
- **THEN** elle accède au détail de l'élément concerné (par exemple la facture en retard)

#### Scenario: Aucune alerte
- **WHEN** aucune situation d'alerte n'existe le jour consulté
- **THEN** la zone d'alertes affiche un état vide explicite plutôt qu'une erreur ou une zone masquée

### Requirement: Prochains RDV Fotostudio affichés
Le tableau de bord SHALL afficher les prochains rendez-vous Fotostudio (date, heure, type de séance), récupérés via le connecteur du hub, sans modifier les données de Fotostudio.

#### Scenario: RDV à venir listés
- **GIVEN** des rendez-vous planifiés dans Fotostudio pour les prochains jours
- **WHEN** Cécile ouvre le tableau de bord
- **THEN** ces rendez-vous s'affichent avec leurs informations principales

#### Scenario: Fotostudio injoignable
- **WHEN** le service Fotostudio est indisponible au chargement du tableau de bord
- **THEN** le reste du tableau de bord s'affiche normalement et la zone RDV signale explicitement l'indisponibilité

### Requirement: Demandes en attente de réponse visibles
Le tableau de bord SHALL afficher les demandes en attente de réponse (statuts « recue » et « qualifiee »), chaque demande étant accessible pour traitement.

#### Scenario: Demandes en attente listées
- **GIVEN** des demandes aux statuts « recue » ou « qualifiee »
- **WHEN** Cécile ouvre le tableau de bord
- **THEN** ces demandes sont visibles et cliquables vers le suivi des demandes

### Requirement: Chargement et ergonomie
Le tableau de bord SHALL se charger en moins de 2 secondes en conditions normales et rester utilisable sur Mac et iPhone (responsive). Les indisponibilités d'une source de données MUST dégrader uniquement la zone concernée.

#### Scenario: Temps de chargement
- **WHEN** le tableau de bord est ouvert dans des conditions normales
- **THEN** l'ensemble des zones s'affiche en moins de 2 secondes

#### Scenario: Dégradation par zone
- **WHEN** une seule des sources de données est indisponible
- **THEN** les autres zones du tableau de bord restent affichées et exploitables
