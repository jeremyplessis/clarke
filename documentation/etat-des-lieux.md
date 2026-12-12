# 📸 État des lieux — le système d'information de Cécile Plessis

> Document de cadrage du projet de refonte du système d'information.
> Date : 12/12/2026
> 📖 Un mot un peu technique qui coince ? Tous les termes sont décryptés dans le [glossaire](glossaire.md).

## 🌱 L'entreprise en deux mots

**Cécile Plessis Photographe**, c'est :

- 👩‍🎨 une entreprise **unipersonnelle** au régime **micro-entreprise** (l'ancêtre de l'auto-entreprise, mais en plus court à dire 😉) ;
- 📷 deux activités : la **photographie sociale** (naissance, nouveau-né, grossesse, famille, mariage, identité) et la **photographie artistique** (collections exposées et vendues) ;
- 📍 un ancrage à **Cahors (Lot)**, auprès des familles du territoire ;
- 🌐 une vitrine en ligne : **[cecileplessis.com](https://cecileplessis.com)**.

## 🍎 L'atelier : tout Apple

Cécile travaille dans un écosystème matériel **100 % Apple** 🍎 :

| Matériel | Rôle |
|---|---|
| 🖥️ **Mac Studio M2** | Poste de travail principal : retouche photo, classeurs, gestion au quotidien |
| 📱 **iPhone 16 Pro** | Nomade : mails, réseaux sociaux, photos, prises de vue |

Concrètement, ça oriente le projet de refonte :

- ✅ la solution retenue doit tourner **sans friction sur Mac et iPhone** (interface agréable sur petit écran, aucune dépendance à Windows) ;
- 🖥️ les machines Apple restent des **clients** : le service sera rendu par un **serveur** distinct, peut-être **auto-hébergé à domicile sous Linux** (voir l'[étude technique](etude-technique.md)).

## 🗺️ La carte des outils (aujourd'hui)

Pour gérer toute son activité, Cécile jongle aujourd'hui avec **une petite douzaine d'outils** qui ne se parlent pas entre eux :

| Outil | À quoi ça sert | Type |
|---|---|---|
| 🌐 [cecileplessis.com](https://cecileplessis.com) | Vitrine : prestations, blog, collections, témoignages, prise de rendez-vous | Site [WordPress](glossaire.md#wordpress) |
| 📋 [Fotostudio](https://www.fotostudio.io/fr) | [CRM](glossaire.md#crm), réservations, contrats, facturation, galeries clients, bons cadeaux | [SaaS](glossaire.md#saas) photo |
| 📊 Excel | Comptabilité, suivi d'activité, gestion des charges | Classeurs locaux |
| 📈 [KPI](https://github.com/jeremyplessis/kpi) | Suivi des demandes et calcul des indicateurs | Appli maison Python/[SQLite](glossaire.md#sqlite) |
| 🤳 Instagram | Présence et prospection sociale | Réseau social |
| 👍 Facebook | Présence et prospection sociale | Réseau social |
| 📌 Pinterest | Présence et prospection (visuels, collections) | Réseau social |
| 📍 Google My Business | Fiche établissement : visibilité sur Google Maps et recherche locale, avis clients | Fiche d'établissement Google |
| 📧 Gmail | Échanges de mails avec les client·es et prospects ; utilisé par Fotostudio pour envoyer ses messages mis en forme | Webmail |
| 🗓️ Metricool (version gratuite) | Programmation et stats des publications sur Google My Business et Pinterest uniquement | SaaS |
| 🤖 Claude Pro | Assistant IA au quotidien : rédaction, analyse, appui | SaaS IA |
| 🎨 [Canva](https://www.canva.com/fr_fr/) (abonnement en cours) | Création des visuels et supports de communication | SaaS création |
| 📝 Word | Mémorisation des réponses rédigées par Claude — impression et conservation papier sur le bureau | Traitement de texte local |
| 🖌️ Retouche photo (clients lourds) | DesignCraft, Lightroom, Photoshop, Evoto, Photomecanic, XnConvert — traitement et retouche des photos sur le Mac Studio | Logiciels locaux (Mac) |

Et voici comment tout ce petit monde s'articule (ou plutôt… cohabite 😅) :

```mermaid
flowchart LR
    subgraph exterieur["🌍 Le monde"]
        clients("Client·es<br/>& prospects")
    end
    subgraph vitrine["✨ Vitrine"]
        site["🌐 Site WordPress"]
        insta["🤳 Instagram"]
        fb["👍 Facebook"]
        pin["📌 Pinterest"]
        gmb["📍 Google My Business"]
    end
    subgraph gestion["🗂️ Gestion (sans lien entre eux)"]
        foto["📋 Fotostudio<br/>CRM · RDV · galeries"]
        excel["📊 Excel<br/>compta · charges"]
        kpi["📈 KPI<br/>suivi · indicateurs"]
        metr["🗓️ Metricool<br/>GMB · Pinterest"]
        word["📝 Word<br/>réponses Claude imprimées"]
    end
    clients --> site
    clients --> insta & fb & pin & gmb
    metr -.-> pin & gmb
    clients -. "demandes" .-> foto
    foto -. "ressaisie 😩" .-> excel
    excel -. "import" .-> kpi
```

<details>
<summary>🔎 Pour les curieux · le détail de chaque outil</summary>

**🌐 Site web (cecileplessis.com)** — vitrine métier sous **WordPress** : pages prestations (mariage, famille, grossesse, nouveau-né), blog, collections artistiques, témoignages et formulaires de prise de rendez-vous. Le site est hébergé chez **OVH** sur un serveur [mutualisé](glossaire.md#hebergement-mutualise), et sa mise en page est réalisée avec l'extension [Thrive Architect](glossaire.md#thrive-architect). C'est le point d'entrée principal des prospects, mais son contenu n'est pas relié aux outils de gestion. Lui aussi dispose d'un connecteur MCP, utilisable pour automatiser des tâches (publications, mises à jour de contenus).

**📋 Fotostudio** — plateforme SaaS dédiée aux photographes : CRM clients, calendrier et réservations en ligne, contrats, facturation, galeries photo livrées aux clients, bons cadeaux, newsletters. C'est l'outil métier le plus complet, mais il n'est pas connecté aux tableaux de suivi ni au site. Il dispose d'un **connecteur [MCP](glossaire.md#mcp)**, qui permet de le piloter depuis un agent IA.

**📊 Excel** — plusieurs classeurs servent de registre historique : comptabilité (recettes/dépenses au régime micro-fiscal), suivi d'activité et gestion des charges. Ces données alimentent les KPI mais demandent une saisie manuelle répétée.

**📈 Outil KPI (github.com/jeremyplessis/kpi)** — application personnalisée développée en interne (**Python 3.13 / SQLite**) : saisie du suivi des demandes, calcul des indicateurs, tableau de bord, import du classeur Excel d'origine. En cours de développement : export PDF et connecteur [Google Analytics 4](glossaire.md#ga4). Il remplace progressivement le classeur Excel de suivi.

**🤳👍📌 Réseaux sociaux (Instagram, Facebook, Pinterest)** — canaux de visibilité et de prospection ; Pinterest valorise notamment les visuels et les collections artistiques.

**📍 Google My Business** — fiche d'établissement Google : visibilité sur **Google Maps** et dans la recherche locale (« photographe Cahors »), gestion des **avis clients**, publication d'actualités et de photos. Essentiel pour le référencement local autour de Cahors.

**📧 Gmail** — boîte mail des échanges avec les client·es et prospects. Gmail est relié à Fotostudio : les messages mis en forme par Fotostudio partent par Gmail, et chaque message client arrivant sur Gmail est automatiquement repris dans Fotostudio et rattaché au dossier du prospect ou du client 🤝.

**🗓️ Metricool** — planification des publications et suivi des statistiques, utilisé **uniquement pour Google My Business et Pinterest** (pas pour Instagram ni Facebook). Abonnement actuel : **version gratuite** (1 marque).

**🤖 Claude (Pro)** — assistant IA utilisé au quotidien pour la rédaction (posts, newsletters, réponses clients), l'analyse et l'appui administratif.

**🎨 Canva** — création des visuels de communication (posts réseaux sociaux, supports imprimés, éléments graphiques), abonnement en cours.

**📝 Word** — mémorisation des réponses rédigées par l'assistant IA (Claude) : Cécile copie les textes utiles dans Word, les imprime et les conserve sur papier sur son bureau. Une mémoire « physique » des meilleures réponses 🤖➡️📄.

**🖌️ Logiciels de retouche photo (clients lourds sur Mac Studio)** — toute la chaîne de post-traitement installée localement : **Adobe Lightroom** et **Adobe Photoshop** (retouche avancée), **Evoto** (sélection et tri de photos par IA), **Photomecanic** (ingestion et renommage rapide des RAW), **XnConvert** (conversion et traitement par lots), **DesignCraft** (mise en page et création graphique). Ces outils restent indispensables au métier de photographe et ne sont pas remis en cause par la refonte du SI — ils constituent le « labo photo » local 🖥️📸.

</details>

## 😅 Ce qui coince aujourd'hui

L'ensemble fonctionne… mais la **dispersion des outils rend la gestion quotidienne compliquée** :

1. 🔀 **Les données sont éparpillées** : infos clients et finances réparties entre Fotostudio, Excel, KPI et le site, sans [source unique de vérité](glossaire.md#source-verite).
2. ⌨️ **Trop de ressaisies** : une même info (une demande, une séance, un paiement) est tapée plusieurs fois — temps perdu et risque d'erreur.
3. 🕶️ **Pas de vue d'ensemble** : aucun endroit où voir ensemble l'activité commerciale, la compta, les KPI et la communication.
4. 💸 **Des abonnements qui s'additionnent** : Fotostudio, Metricool, Canva, Claude Pro… parfois pour des besoins qui se recouvrent.
5. 💾 **Des données fragiles** : la compta et l'historique reposent en partie sur des classeurs locaux, peu sauvegardés, peu automatisés.
6. 🧱 **Vitrine et gestion déconnectées** : les mails clients sont certes rattachés automatiquement au dossier Fotostudio, mais rien ne circule entre le site, les réseaux et les tableaux de suivi (compta, KPI, galeries).

<details>
<summary>🔎 Pour les curieux · le détail des risques techniques</summary>

- Fotostudio et le site WordPress disposent de connecteurs [MCP](glossaire.md#mcp) : l'automatisation est possible, mais ces connecteurs doivent être maintenus au fil des évolutions des outils.
- Les [API](glossaire.md#api) d'Instagram/Facebook/Pinterest restreignent la publication automatique depuis un outil tiers ; Metricool reste utile pour cela.
- Les classeurs Excel locaux ne disposent ni de sauvegarde automatisée ni de contrôle de cohérence ; l'outil KPI (SQLite) sauvegarde déjà la base, mais la donnée de référence reste double.
- Les demandes passant par le site arrivent par e-mail et sont automatiquement rattachées au dossier du client dans Fotostudio — mais elles ne remontent ni dans Excel ni dans l'outil KPI (ressaisie).

</details>

## 🎯 Ce qu'on veut : un outil unique qui bosse pour Cécile

Le but du projet : **créer un outil unique** qui couvre tous ces besoins et **automatise au maximum le [workflow](glossaire.md#workflow)** — moins de saisie manuelle, plus de choses qui se font toutes seules ✨.

- ✅ **Gestion clients et demandes** : suivi des demandes entrantes (site, réseaux), CRM et historique client.
- ✅ **Planification** : agenda des séances, réservations, rappels.
- ✅ **Comptabilité micro-entreprise** : recettes, charges, régime micro-fiscal, exports pour la déclaration.
- ✅ **Suivi d'activité et [KPI](glossaire.md#kpi)** : reprise des indicateurs existants de l'outil KPI, tableau de bord consolidé.
- ✅ **Communication** : planification des publications réseaux sociaux, statistiques d'audience, visuels.
- ✅ **Appui IA** : un assistant IA intégré dans le quotidien.
- ✅ **Tâches planifiées** : confier au système les envois de mails, les relances, l'établissement du planning de travail de Cécile… bref, tout ce qui peut s'anticiper 🗓️.
- ✅ **Vitrine cohérente** : en lien avec le site web existant (ou refonte intégrée, selon l'étude).
- ✅ **Référencement du site à jour** : l'outil maintient le [référencement naturel (SEO)](glossaire.md#seo) du site Internet à jour (mises à jour techniques, contenus, performance).

🤖 **L'intégration d'un [agent IA](glossaire.md#agent-ia)**, 🔗 **l'interconnexion des outils existants**, ou les deux à la fois, constituent une **piste sérieuse** : faire en sorte que les étapes récurrentes (demande → rendez-vous → séance → galerie → facturation → suivi) s'enchaînent automatiquement, sans ressaisie.

<details>
<summary>🔎 Pour les curieux · workflow actuel cible</summary>

```mermaid
flowchart LR
    D("📥 Demande") --> R("🗓️ Rendez-vous")
    R --> S("📸 Séance")
    S --> G("🖼️ Galerie")
    G --> F("🧾 Facturation")
    F --> S2("📈 Suivi & KPI")
```

La plupart des flèches demandent aujourd'hui une intervention manuelle dans un outil différent. L'objectif de l'outil unique est que chaque étape alimente automatiquement la suivante.

</details>

## 🗺️ Et maintenant ?

1. 🛠️ **Étude technique** : analyser les solutions possibles (voir l'[étude technique](etude-technique.md)).
2. 📋 **Cahier des charges** : rédiger le cahier des charges de l'outil unique, versionné au format `AAAAMMJJTHHMM`.
3. 🚀 **Réalisation** : implémentation sur la base du cahier des charges validé.
