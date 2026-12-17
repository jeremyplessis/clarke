# Tasks — F09 : Flow F1 — demande site → Fotostudio → KPI automatique

## 1. Préparation du flow et du prompt

- [ ] 1.1 Créer le flow Activepieces `demande-site-to-kpi` déclenché par le webhook du site WordPress, et documenter le contrat du payload attendu dans `hub/flows/` — vérification : une demande fictive soumise déclenche le flow (visible dans l'historique d'exécution)
- [ ] 1.2 Finaliser le prompt `agent-ia/prompts/demande-reponse.md` au format A.5 (ton, consignes : lien page séance, appel 15 min, pas de prix par écrit, sortie = texte du mail) — vérification : le prompt chargé depuis la couche agent-ia produit un brouillon conforme avec des données fictives

## 2. Création du client et de la demande

- [ ] 2.1 Implémenter l'étape « rattachement client » : recherche par email puis création (`POST /clients`, source « site ») — vérification : une demande fictive d'un email inconnu crée le client ; le même email ne crée jamais de doublon
- [ ] 2.2 Implémenter l'étape « création demande » (`POST /demandes`, statut `recue`, canal `formulaire`, type de séance et contenu transmis) — vérification : la demande apparaît au statut « recue » dans le pipeline `/demandes` de clarke
- [ ] 2.3 Tester le traitement de plusieurs demandes rapprochées — vérification : chaque demande est traitée intégralement, aucune n'en bloque une autre

## 3. Brouillon IA et dépôt Fotostudio

- [ ] 3.1 Implémenter l'appel à la couche agent-ia avec les données client + demande, et récupérer le brouillon — vérification : le brouillon intègre les données (nom, type de séance) et respecte le format de sortie du prompt
- [ ] 3.2 Implémenter le dépôt du brouillon dans Fotostudio via le connecteur MCP, rattaché à la demande, sans envoi au prospect — vérification : le brouillon est visible dans Fotostudio en statut « brouillon »
- [ ] 3.3 Implémenter le passage de statut `recue` → `qualifiee` après dépôt (`PATCH /demandes/{id}`) — vérification : la demande affiche « qualifiee » dans clarke après dépôt du brouillon

## 4. Gestion des cas d'erreur

- [ ] 4.1 Implémenter la branche « demande sans email » — vérification : aucune demande orpheline ni client incomplet créé, incident tracé et signalé à Cécile
- [ ] 4.2 Implémenter le traçage des échecs d'étape (MCP Fotostudio injoignable, agent IA en erreur) — vérification : l'erreur est tracée avec l'étape en cause, la demande reste « recue », les demandes suivantes sont traitées
- [ ] 4.3 Rejouer manuellement un flow après incident — vérification : la reprise aboutit au même résultat final (brouillon déposé, statut « qualifiee »)

## 5. Recette de bout en bout et documentation

- [ ] 5.1 Exporter et versionner le flow dans `hub/flows/` — vérification : le flow est importable depuis le dépôt sur un hub vierge
- [ ] 5.2 Réaliser le test complet du calendrier : 5 demandes fictives via le formulaire — vérification : pour chacune, client créé, demande « recue » puis « qualifiee », brouillon dans Fotostudio, sans intervention
- [ ] 5.3 Rédiger la documentation du flow (`docs/` : déroulé, points de contrôle, procédure de rejeu) — vérification : une reprise d'incident est exécutable en suivant uniquement la documentation

## Workflow follow-up

- Fournir à Cécile les cas de tests F09 (5 demandes fictives via le formulaire ; vérifier client créé, demande « recue », brouillon dans Fotostudio ; demande sans email gérée gracieusement) avec données de test et résultat attendu.
- Recette : critère Phase 2 du cahier des charges — 5 demandes fictives passent de bout en bout sans intervention, validé par Cécile.
- Recette signée par Cécile.
- `openspec archive change f09-flow-demande-site` après validation.
- Commit `feat: F09 flow demande site → Fotostudio → KPI (@F09)`.
