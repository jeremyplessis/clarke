# 📋 Cahier des charges — Refonte du système d'information de Cécile Plessis Photographe

> **Version : `20261214T2353`**
> Document de référence pour la réalisation du projet de refonte, élaboré à partir de l'[état des lieux](etat-des-lieux.md), de l'[étude technique](etude-technique.md) et du [recueil des cas d'utilisation](fiches-cas-utilisation/index.md) (échauffement + fiches A à L + questions transverses).
> 📖 Un mot un peu technique qui coince ? Tous les termes sont décryptés dans le [glossaire](glossaire.md).

---

## 🎯 Résumé exécutif

Cécile Plessis Photographe exerce en micro-entreprise à Cahors, sur deux activités (photographie sociale et artistique), avec un écosystème 100 % Apple. Son système d'information actuel disperse les données entre une douzaine d'outils non reliés, ce qui cause ressaisies, oublis et absence de vision d'ensemble.

Le présent cahier des charges retient la **piste C — architecture mixte** recommandée par l'[étude technique](etude-technique.md) 🌿 :

- 🏢 un **cœur métier sur mesure** (compta, charges, KPI, demandes) développé à partir du socle [KPI](glossaire.md#kpi) existant ;
- 📋 **Fotostudio conservé** pour les réservations, contrats, facturation et galeries ;
- 🌐 **site WordPress conservé** comme vitrine ;
- 🤖 un **hub d'automatisation** ([Activepieces](glossaire.md#activepieces), libre et gratuit) + un **agent IA interchangeable** pour relier le tout et automatiser le [workflow](glossaire.md#workflow).

**Planning** : 5 à 8 mois à temps partiel, livrable par étapes. **Coût de réalisation** : ≈ 250 à 950 € de dépense réelle. **Coût annuel** : ≈ 750 à 1 400 €/an.

---

## 🧭 Contexte et objectifs

### L'entreprise

| Élément | Détail |
|---|---|
| Entreprise | Cécile Plessis Photographe — micro-entreprise, Cahors (Lot) |
| Activités | Photographie sociale (naissance, famille, mariage, identité) + artistique (expos, ventes d'œuvres) |
| Vitrine | [cecileplessis.com](https://cecileplessis.com) — WordPress chez OVH (mutualisé), mis en page avec Thrive Architect |
| Écosystème | Mac Studio M2 + iPhone 16 Pro — 100 % Apple |
| Saisonnalité | Fort en été, creux en janvier–février–mars |

### Objectifs du projet

1. **Supprimer la double saisie** là où elle coûte le plus (compta, charges, suivi des demandes) — fiches C, D, H, J, K.
2. **Donner une vision d'ensemble** (KPI consolidés) — fiche K.
3. **Automatiser les tâches récurrentes** (mails, relances, planning) — fiches I, L, questions transverses.
4. **Conserver ce qui marche** (Fotostudio, site, Metricool) sans les réinventer.
5. **Rester sobre et maîtrisable** : open source au maximum, agent IA interchangeable, compatible Apple.

### Anti-but 🚫

> *« Qu'est-ce qui ferait dire que l'outil est raté, même s'il fonctionne ? »* → **Qu'il fasse perdre du temps.**

---

## 🏗️ Architecture retenue — Piste C (mixte)

```mermaid
flowchart TB
    subgraph exterieur["🌍 Entrées"]
        site["🌐 Site WordPress<br/>(formulaire, MCP)"]
        rs["🤳 Instagram · Facebook · Pinterest<br/>📍 Google My Business"]
        mail["📧 Gmail"]
    end
    subgraph hub["🤖 Hub d'automatisation + Agent IA interchangeable"]
        ap(("⚙️ Activepieces<br/>(libre, gratuit, auto-hébergé)"))
        ia["🧠 Agent IA<br/>(Claude / Mistral / autre — interchangeable)"]
    end
    subgraph coeur["🏢 Cœur métier sur mesure (socle KPI existant)"]
        db[("💽 SQLite")]
        compta["💰 Compta & charges"]
        kpi["📈 KPI & demandes"]
    end
    foto["📋 Fotostudio<br/>(RDV · contrats · factures · galeries)"]
    metr["🗓️ Metricool<br/>(GMB · Pinterest)"]

    site --> ap
    rs --> metr --> ap
    mail --> ap
    ap <--> foto
    ap <--> coeur
    ap <--> ia
    coeur --> db
```

### Les trois briques

| Brique | Rôle | Technologie | Licence / coût |
|---|---|---|---|
| 🏢 **Cœur métier** | Compta, charges, KPI, demandes — la source de vérité pour ces données | Python 3.13 / [SQLite](glossaire.md#sqlite), étendu depuis l'outil KPI existant | Libre, 0 € |
| 🤖 **Hub + agent IA** | Orchestration des flux, tâches planifiées, agent IA interchangeable | [Activepieces](glossaire.md#activepieces) auto-hébergé + agent IA branché via [MCP](glossaire.md#mcp) / API compatible OpenAI | Activepieces : MIT, 0 € — agent IA : abonnement chat (~15–22 €/mois) + API au token (~1–70 €/an selon modèle) |
| 📋 **Fotostudio + site** | Réservations, contrats, facturation, galeries, vitrine | SaaS existants, connecteurs MCP | Fotostudio 29 €/mois, site déjà en place |

### Hébergement

- Le cœur métier et le hub tournent sur un **serveur distinct** des machines de Cécile : **VPS** (~8 €/mois) ou **serveur dédié à domicile sous Linux** (électricité ~30–60 €/an, maintenance à assumer).
- Le site WordPress reste sur son hébergement mutualisé OVH (inchangé).
- Sauvegardes automatiques de la base SQLite et des configurations du hub.

---

## ⚙️ Exigences transverses

| Exigence | Détail | Source |
|---|---|---|
| 🍎 **100 % compatible Apple** | Interface utilisable sur Mac et iPhone, aucune dépendance Windows | AGENTS.md, état des lieux |
| 🔄 **Agent IA interchangeable** | Branché derrière une interface standard (MCP / API OpenAI), prompts et outils versionnés dans le dépôt, changement d'agent = changement de config | AGENTS.md, étude technique |
| 🆓 **Open source et gratuit au maximum** | Briques cœur en logiciels libres (Activepieces MIT, SQLite, Python), aucun nouveau SaaS payant sans justification explicite | AGENTS.md, étude technique |
| ⏰ **Tâches planifiées** | Envois de mails, relances, planning de travail confiés au hub | AGENTS.md, fiche L |
| 🔔 **Notifications** | Dans l'appli + récap hebdomadaire + alerte iPhone pour RDV < 1h et relance client en retard | Questions transverses |
| 💾 **Données** | Tout conserver indéfiniment ; exports à définir plus tard | Questions transverses |
| 🔒 **RGPD** | Données clients sécurisées, droit à l'effacement, information des clients | Étude technique, migration C→B |
| 🔍 **SEO** | Maintenir le référencement naturel du site à jour | État des lieux |

---

## 📐 Spécifications fonctionnelles

Chaque domaine reprend les enseignements des fiches du [recueil des cas d'utilisation](fiches-cas-utilisation/index.md). Les priorités sont celles exprimées par Cécile : **S** = bloquant, **C** = important, **W** = souhaitable.

### 1. Cœur métier — Comptabilité, charges, déclarations (fiches D, H, J — priorité S/C)

| Besoin | Détail | Priorité |
|---|---|---|
| Supprimer la chaîne manuelle facture → Excel → comptes → papier | Dès réception d'un paiement, marquer la facture réglée dans Fotostudio, générer les écritures compta, calculer les charges | **S** (fiche D) |
| Calcul automatique du montant URSSAF trimestriel | Depuis les écritures, sans recalcul manuel | **C** (fiche H) |
| Fiabiliser la comptabilité artiste | Remplacer le vieux Excel (onglets en doublon, formules cassées) par la base unique du cœur métier | **W** (fiche J) |
| Déclaration URSSAF automatisée si possible | Pré-remplissage, à défaut : alerte + montant calculé | **C** (fiche H) |

### 2. Cœur métier — KPI et pilotage (fiche K — priorité C)

| Besoin | Détail | Priorité |
|---|---|---|
| Un seul endroit pour tous les chiffres | CA du mois vs année précédente, nombre de demandes, taux de conversion — depuis Fotostudio + compta, sans ressaisie | **C** |
| Alertes intelligentes | « Ce qui ne va pas » + conseils d'amélioration dans le récap hebdo | **C** |

### 3. Cœur métier — Suivi des demandes (fiche C — priorité S)

| Besoin | Détail | Priorité |
|---|---|---|
| Saisie automatique dans le suivi dès l'arrivée dans Fotostudio | Supprimer la double saisie Fotostudio → KPI | **S** |
| Brouillon de réponse automatique | Prêt à relire et envoyer, depuis un modèle personnalisé | **S** |

### 4. Hub + agent IA — Flux automatisés (fiches A, B, C, F, G, I — priorités S/C/W)

| Flux | Déclencheur | Action automatique | Priorité |
|---|---|---|---|
| Demande site → Fotostudio → KPI | Nouveau message via formulaire | Rattacher au dossier + saisir dans le suivi + brouillon de réponse | **S** (C) |
| Publication réseaux sociaux | Nouvelle story/post prepared | Construction du visuel (gabarits) + programmation via Metricool (GMB, Pinterest) | **S** (A) — Instagram manuel (API restreintes) |
| Réponse demande entrante (WhatsApp/Instagram) | Message reçu | Brouillon de réponse dans l'app de messagerie | **W** (B) |
| Post-traitement | Séance terminée | Tri Photomechanic, import LR, traitement assisté, galerie Fotostudio, mail client | **C** (F) |
| Facture de solde | Mail de rappel envoyé | Création automatique dans Fotostudio | **W** (G) |
| Relance fidélisation (1 an bébé) | Date anniversaire | Mail programmé personnalisé (prénom, civilité) envoyé automatiquement | **W** (I) |

### 5. Tâches planifiées et planning (fiche L — priorité C)

| Besoin | Détail | Priorité |
|---|---|---|
| Planning hebdomadaire généré automatiquement | Depuis les RDV Fotostudio + tâches récurrentes, avec pré-cochage des actions auto | **C** |
| Alertes RDV | Notification iPhone < 1h avant | **C** |
| Rappels chèque à déposer | Alerte quand paiement par chèque non déposé | **S** (D) |

### 6. Fotostudio conservé (fiches B, C, D, E, F, G)

Fotostudio reste l'outil de réservation, contrats, facturation et galeries. Le hub s'y connecte via son **connecteur MCP** (exports CSV / webhooks en secours). Aucune modification de Fotostudio lui-même.

### 7. Site WordPress conservé (fiche A, SEO)

Le site reste la vitrine. Son connecteur MCP permet de pousser des contenus (blog, collections). Le référencement naturel (SEO) est maintenu à jour (mises à jour techniques, contenus, performance).

### 8. Photographie artistique (fiche J — priorité W)

Ventes d'œuvres tracées dans le cœur métier (compta artiste), veille automatique des opportunités d'exposition avec envoi de candidatures.

---

## 🚧 Périmètre et hors périmètre v1

| Dans le périmètre v1 ✅ | Hors périmètre v1 ❌ (peut attendre la migration C→B) |
|---|---|
| Cœur métier : compta, charges, KPI, demandes | CRM complet avec historique Fotostudio migré |
| Hub Activepieces + agent IA interchangeable | Agenda et réservations dans le cœur (Fotostudio reste) |
| Flux demande → Fotostudio → KPI automatique | Galeries clients dans le cœur (Fotostudio reste) |
| Flux facture → compta automatique | Contrats/facturation dans le cœur (Fotostudio reste) |
| Planning hebdo auto + alertes RDV | Publication auto Instagram/Facebook (API restreintes, Metricool reste) |
| Relances fidélisation (1 an bébé) | Module photo artistique avancé (veille auto d'expos en v1, le reste plus tard) |
| Notifications (appli + récap hebdo + iPhone) | Refonte du site WordPress (hors sujet, Thrive Architect conservé) |
| Sauvegardes automatiques BDD + configs | Application mobile native iOS dédiée |

---

## ✅ Critères d'acceptation et recette

Chaque phase se termine par une **recette** validée par Cécile selon des critères mesurables :

| Phase | Critère d'acceptation | Comment vérifier |
|---|---|---|
| Phase 1 — Cœur métier | Une facture Fotostudio génère automatiquement les écritures compta + le calcul des charges, sans aucune saisie manuelle dans Excel | Test sur 3 factures réelles (acompte, solde, carte cadeau) |
| Phase 1 — Cœur métier | Le montant URSSAF trimestriel se calcule seul depuis les écritures | Comparaison avec le calcul manuel actuel sur un trimestre passé |
| Phase 2 — Hub + IA | Une demande arrivant via le formulaire du site est rattachée à Fotostudio ET saisie dans le suivi, sans intervention | Test avec 5 demandes fictives |
| Phase 2 — Hub + IA | L'agent IA peut être remplacé par un autre modèle en changeant une seule configuration | Test avec 2 fournisseurs différents (ex. Claude → Mistral) |
| Phase 3 — Tâches planifiées | Le planning de la semaine suivante est généré automatiquement chaque dimanche soir, avec alertes RDV | Vérification sur 4 semaines consécutives |
| Phase 3 — Tâches planifiées | La relance « 1 an bébé » part automatiquement avec le prénom et la civilité personnalisés | Test avec 2 familles fictives |
| Phase 4 — Rodage | Aucune régression sur les outils existants (Fotostudio, site) pendant 4 semaines | Checklist de non-régression + entretiens avec Cécile |

> 🚫 **Anti-but vérifié à chaque recette** : « Est-ce que ça fait gagner du temps à Cécile, ou est-ce que ça lui en fait perdre ? »

---

## 🧑‍💼 Gouvernance du projet

| Rôle | Qui | Responsabilité |
|---|---|---|
| 🎯 **Porteuse du projet** | Cécile | Orientations, validation des recettes, décisions métier |
| 🔧 **Appui technique** | Jérémy | Revue du code, revue des choix techniques, aide sur l'infrastructure |
| 🤖 **Développement** | Agent IA (Claude Pro ou supérieur) | Implémentation guidée par Cécile, revue par Jérémy |

**Rituel** : point d'étape hebdomadaire (30 min, visio) — avancement vs planning, blocages, décisions à prendre. Chaque phase se termine par une recette formalisée (checklist signée par Cécile).

---

## 🔧 Spécifications techniques

| Couche | Choix | Justification |
|---|---|---|
| Langage / framework cœur | Python 3.13 (socle KPI existant) | Réutilise le code déjà éprouvé, pas de réécriture |
| Base de données | [SQLite](glossaire.md#sqlite) (fichier unique) | Simple, sauvegardable, suffisant pour une micro-entreprise |
| Hub d'automatisation | [Activepieces](glossaire.md#activepieces) auto-hébergé (licence MIT) | Libre, gratuit, support MCP natif, 100 % auto-hébergeable |
| Agent IA | Interchangeable via [MCP](glossaire.md#mcp) / API compatible OpenAI | Aucune dépendance fournisseur (exigence transverse) |
| Prompts et outils de l'agent | Versionnés dans le dépôt git du projet | Indépendants du fournisseur, traçables |
| Interface utilisateur | Web responsive (Mac + iPhone), aucune appli native | 100 % compatible Apple sans développement natif |
| Hébergement | VPS (~8 €/mois) ou serveur dédié à domicile sous Linux | Cœur + hub sur serveur distinct des postes clients |
| Sauvegardes | BDD SQLite + configs hub : backup auto quotidien + copie externe hebdomadaire | Protection contre perte/panne |
| Sécurité | HTTPS, authentification forte, mots de passe hashés, [RGPD](glossaire.md#rgpd) (droit à l'effacement, information) | Conformité légale, protection des données clients |

---

## 📖 Documentation livrable

À la fin du projet, les documents suivants seront produits et versionnés :

- 📘 **Manuel utilisateur** pour Cécile (md + HTML) : comment utiliser le cœur métier au quotidien.
- 📗 **Documentation technique** (md + HTML) : schéma de la base de données, architecture, procédures de déploiement, de sauvegarde et de restauration.
- 🤖 **Prompts et définitions d'outils de l'agent IA** : versionnés dans le dépôt, documentés indépendamment du fournisseur.
- 📋 **Cahier de recette** : résultats des tests de chaque phase, signé par Cécile.
- 🔄 **Feuille de route migration C→B** : déjà rédigée ([migration C vers B](migration-c-vers-b.md)).

---

## 🗓️ Planning de réalisation

> Rythme : **temps partiel, 1 à 2 jours/semaine** de guidage par Cécile, développement majoritairement assuré par un agent IA (Claude Pro ou supérieur), avec l'appui de Jérémy pour la revue.

```mermaid
gantt
    title Planning de réalisation — Piste C (5 à 8 mois)
    dateFormat YYYY-MM
    axisFormat %b %Y
    section 🏢 Cœur métier
    Socle KPI + base SQLite sécurisée     :a1, 2027-01, 3w
    Module compta & charges              :a2, after a1, 4w
    Module KPI & demandes                  :a3, after a2, 3w
    section 🤖 Hub + Agent IA
    Déploiement Activepieces (VPS/domicile) :b1, after a1, 2w
    Agent IA interchangeable (MCP)        :b2, after b1, 2w
    Flux demande → Fotostudio → KPI       :b3, after a3, 3w
    Flux facture → compta automatique      :b4, after b3, 3w
    section ⏰ Tâches planifiées
    Planning hebdo auto + alertes        :c1, after b4, 2w
    Relances fidélisation (1 an, etc.)    :c2, after c1, 2w
    Brouillons réponses (WhatsApp/Insta) :c3, after c2, 2w
    section 🧪 Rodage
    Tests avec Cécile, ajustements        :d1, after c3, 4w
    Recette finale                        :milestone, after d1, 0d
```

| Phase | Contenu | Durée | Cumul |
|---|---|---|---|
| **Phase 1 — Cœur métier** | Socle sécurisé, compta & charges, KPI & demandes | 10 semaines | ~2,5 mois |
| **Phase 2 — Hub + IA** | Activepieces déployé, agent IA interchangeable branché, flux demande et facture automatisés | 10 semaines | ~5 mois |
| **Phase 3 — Tâches planifiées** | Planning auto, relances, brouillons de réponses | 6 semaines | ~6,5 mois |
| **Phase 4 — Rodage** | Tests, ajustements, recette avec Cécile | 4 semaines | **~7,5 mois** |

> Marge d'incertitude : ±30 % sur les durées. Scénarios : rapide 5 mois, nominal 7–8 mois, prudent 9 mois.

### 🎁 Concrètement pour Cécile, phase par phase

| Phase | Ce qui change dans ton quotidien |
|---|---|
| **Phase 1** | Dès le mois 2, la compta se fait toute seule : plus besoin de recopier les factures dans Excel. Le montant URSSAF se calcule tout seul. |
| **Phase 2** | Dès le mois 5, une demande sur le site arrive directement dans ton suivi, avec un brouillon de réponse prêt à envoyer. Tes factures alimentent la compta sans que tu touches à rien. |
| **Phase 3** | Chaque dimanche soir, ton planning de la semaine arrive tout fait. Les relances clients (1 an bébé, etc.) partent toutes seules. Tes RDV sont alertés sur ton iPhone. |
| **Phase 4** | On teste tout ensemble, on ajuste, et tu valides chaque étape avant qu'on passe à la suivante. |

---

## 💶 Budget

### Coût de réalisation (dépense réelle)

| Poste | Estimation |
|---|---|
| 🤖 Abonnement agent IA (Claude Pro ~21 €/mois × 8 mois, ou supérieur si besoin) | ≈ 170 – 800 € |
| ☁️ Infrastructure (VPS ~8 €/mois × 8 mois + domaine) | ≈ 100 – 150 € |
| **Total** | **≈ 250 – 950 €** |

### Temps humain de guidage (valorisé à titre indicatif, pas une dépense)

Cécile + Jérémy : ≈ 100 à 150 h, valorisés ≈ 5 000 à 7 500 € à 50 €/h.

### Coût annuel en exploitation

| Poste | €/an |
|---|---|
| Fotostudio (29 €/mois) | 348 € |
| Metricool (gratuit 1 marque) | 0 – 250 € |
| Canva (conservé) | ~120 € |
| Claude Pro (chat quotidien) | ~252 € |
| API IA agent (modèle léger type Haiku/Small) | ≈ 20 – 50 € |
| Activepieces auto-hébergé (MIT) | 0 € |
| Hébergement cœur + hub (VPS) | ~100 € |
| Domaine | ~15 € |
| **Total annuel** | **≈ 750 – 1 400 €/an** (marge haute si modèle IA premium) |

> 🏠 Option serveur à domicile : retrancher ~100 €/an de VPS, ajouter ~30–60 €/an d'électricité.

---

## ⚠️ Risques et points d'attention

| Risque | Niveau | Mitigation |
|---|---|---|
| 🔌 Connecteurs MCP Fotostudio/site à maintenir | 🟡 Moyen | Exports CSV / webhooks en secours ; tests à chaque mise à jour |
| 🔄 Cohérence des données cœur ↔ Fotostudio | 🟡 Moyen | Le cœur est la source de vérité pour compta/KPI ; Fotostudio pour RDV/factures |
| 📉 Sous-estimation du périmètre | 🟡 Moyen | Livraison par phases avec validation à chaque étape |
| 🖼️ Stockage futur des galeries (si migration vers B) | 🟢 Faible | Hors périmètre v1 — documenté dans la [migration C→B](migration-c-vers-b.md) |
| 🧑‍💻 Disponibilité de Cécile pour valider | 🟢 Faible | Rythme temps partiel déjà intégré |

---

## 🔗 Documents de référence

- [État des lieux du SI](etat-des-lieux.md) — le constat de départ
- [Étude technique](etude-technique.md) — les trois pistes et la recommandation C
- [Recueil des cas d'utilisation](fiches-cas-utilisation/index.md) — échauffement + fiches A à L + questions transverses
- [Migration C vers B](migration-c-vers-b.md) — la feuille de route long terme
- [Glossaire](glossaire.md) — tous les termes techniques expliqués

---

## 📌 Prochaines étapes

1. ✅ Validation de ce cahier des charges par Cécile
2. 🏗️ Démarrage de la Phase 1 (cœur métier) — socle KPI + compta
3. 🔄 Mise en place du hub Activepieces en parallèle
