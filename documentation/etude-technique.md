# 🛠️ Étude technique — trois pistes pour un outil qui bosse pour toi

> Analyse comparative des solutions pour l'outil unique visé (voir l'[état des lieux](etat-des-lieux.md)).
> Date : 12/12/2026
> 📖 Un mot un peu technique qui coince ? Tous les termes sont décryptés dans le [glossaire](glossaire.md).

Objectif : transformer le petit bazar d'outils décrit dans l'état des lieux en **un système qui travaille pour Cécile**, avec un maximum d'automatisation 🤖.

## 🧭 Les trois pistes étudiées

| Piste | L'idée en une phrase |
|---|---|
| 🧩 **A — Interconnexion** | On garde tous les outils actuels, on les branche entre eux avec un [hub d'automatisation](glossaire.md#hub-automatisation) et un [agent IA](glossaire.md#agent-ia) |
| 🏗️ **B — Outil unique sur mesure** | On développe une application qui remplace Fotostudio, Excel/KPI et Metricool, avec l'agent IA intégré |
| 🌿 **C — Mixte** | On développe le cœur métier (compta, charges, [KPI](glossaire.md#kpi), demandes), on garde Fotostudio et le site, et on relie tout avec un hub + agent IA |

### 🔄 Une exigence commune aux trois pistes : un agent IA interchangeable

Quelle que soit la piste retenue, **l'agent IA chargé de l'automatisation doit être interchangeable** : aucune dépendance à un agent plutôt qu'un autre (Claude, ChatGPT, Gemini, Mistral, modèle local… 🤝).

Concrètement :

- 🧩 l'agent est un **composant branché derrière une interface standard**, jamais câblé en dur dans le reste du système ;
- 🗺️ ses [prompts](glossaire.md#prompt), outils et [mémoires](glossaire.md#memoire) sont **documentés et versionnés** indépendamment du fournisseur ;
- 🔁 **changer d'agent = changer une configuration, pas réécrire l'outil**.

Les bénéfices : choisir au meilleur rapport qualité/prix, continuer à fonctionner même si un fournisseur change ses tarifs ou ses conditions, et ne perdre aucun savoir-faire en route ✨.

<details>
<summary>🔎 Pour les curieux · comment on rend ça concret techniquement</summary>

- **Orchestration découplée** : Activepieces gère les flux ; l'agent IA est appelé comme un nœud interchangeable du hub, pas comme le cœur du système.
- **Interfaces standard** : appels via des [API](glossaire.md#api) compatibles OpenAI et/ou un protocole ouvert comme [MCP](glossaire.md#mcp) (Model Context Protocol) pour brancher outils et données, quel que soit le fournisseur. Fotostudio et le site WordPress disposent déjà de connecteurs MCP : l'automatisation peut s'appuyer dessus dès le départ.
- **Couche d'abstraction fournisseur** (ex. LiteLLM ou équivalent) : un seul endroit à modifier pour changer d'agent.
- **Prompts et définitions d'outils stockés dans le dépôt** du projet, pas dans la console d'un fournisseur — ils suivent le projet, pas l'abonnement.

</details>

<details>
<summary>🔎 Pour les curieux · les hypothèses derrière les estimations</summary>

Les estimations reposent sur des hypothèses explicites, à affiner dans le cahier des charges :

- **Équipe de réalisation** : le développement est **majoritairement réalisé par un agent IA Claude Pro** (ou un abonnement supérieur si nécessaire), **guidé par Cécile** (orientations, validation) et **aidé par Jérémy** (revue, appui technique).
- **Rythme de travail** : temps partiel, 1 à 2 jours par semaine de disponibilité pour guider, tester et valider (l'activité photo continue par ailleurs).
- **Coût de réalisation** : la **dépense réelle** se limite aux abonnements (Claude Pro ~21 €/mois, jusqu'à ~100 €/mois pour un abonnement supérieur si nécessaire) et à l'infrastructure (VPS, domaine). Le **temps humain de guidage** est estimé à environ un tiers de la charge et **valorisé indicativement à 50 €/h** à titre de comparaison — ce n'est pas une dépense.
- **Prix des abonnements** : tarifs constatés en décembre 2026 (TTC) — Fotostudio dès 29 €/mois, Metricool offre gratuite pour 1 marque (payant au-delà, ~20 $/mois), Activepieces **gratuit en auto-hébergé** (licence MIT, sur [VPS](glossaire.md#vps) ~8 €/mois), Claude Pro ~21 €/mois, Canva ~13 €/mois (~120 €/an).
- **Marge d'incertitude** : les durées et coûts sont donnés à **±30 %** ; les coûts annuels dépendent de l'usage réel (galerie, volume IA).
- **Écosystème matériel** : Cécile travaille **uniquement sous Apple** (iPhone 16 Pro, Mac Studio M2) — les machines de Cécile sont des **clients** ; la solution doit être **pleinement compatible macOS / iOS**, sans dépendance à Windows.
- **Hébergement** : le service sera rendu par un **serveur** distinct des machines de Cécile — soit un **serveur dédié à domicile** (auto-hébergé, probablement **sous Linux**) 🏠, soit des VPS. L'auto-hébergement peut remplacer les VPS (Activepieces, cœur métier, stockage des galeries) et faire économiser ~100 à 300 €/an de location ; il ne reste que l'électricité (~30 à 60 €/an), contre une maintenance, des sauvegardes et un accès distant à sécuriser soi-même.
- **Site web existant** : le site WordPress est hébergé chez **OVH sur un serveur [mutualisé](glossaire.md#hebergement-mutualise)** et mis en page avec [Thrive Architect](glossaire.md#thrive-architect). Ce serveur mutualisé **ne peut pas héberger le hub ni l'outil sur mesure** (on ne contrôle ni la machine ni ses réglages) : ceux-ci auront leur propre serveur (VPS ou serveur dédié à domicile, voir ci-dessus) — d'où le poste « hébergement » des estimations. Le site, lui, reste un simple interlocuteur : il participe via son connecteur MCP, on ne touche ni à son hébergement ni à ses réglages.

</details>

### 🆓 Une exigence commune aux trois pistes : open source et gratuit au maximum

Quelle que soit la piste retenue, **les outils logiciels retenus doivent être au maximum open source et gratuits** 🌱 : hub d'automatisation, base de données, serveur, bibliothèques… Un composant payant n'est envisagé qu'en dernier recours, lorsqu'aucun équivalent libre satisfaisant n'existe, et ce choix doit être justifié explicitement. Concrètement :

- 🧩 les briques cœur (hub, stockage, base de données) s'appuient sur des logiciels **libres, auto-hébergeables et sans coût de licence** (ex. Activepieces, licence MIT, gratuit en auto-hébergé) ;
- 🔁 les [SaaS](glossaire.md#saas) propriétaires existants (Fotostudio, Metricool, Canva) sont conservés tant qu'ils apportent une valeur irremplaçable, mais aucune nouvelle brique payante n'est ajoutée sans justification ;
- 📉 cette exigence vise à **minimiser le coût annuel récurrent** et à **garder la maîtrise** des outils (pas de dépendance à un éditeur qui change ses tarifs ou ferme).

## 🧩 Piste A — Interconnexion des outils existants

### 💡 Le principe

On ne change rien : Fotostudio, le site WordPress, Excel/KPI, Metricool, Canva et Claude restent en place. On ajoute par-dessus un [hub d'automatisation](glossaire.md#hub-automatisation) ([Activepieces](glossaire.md#activepieces)) et un [agent IA](glossaire.md#agent-ia) **interchangeable** (voir l'exigence transverse 🔄) qui font circuler les informations, en s'appuyant notamment sur les connecteurs MCP de Fotostudio et du site WordPress : les demandes du site arrivent toutes seules dans Fotostudio et le KPI, la facturation Fotostudio met à jour la compta, l'IA prépare les récapitulatifs et les contenus. Le hub prend aussi en charge les **tâches planifiées** : envois de mails, relances, établissement du planning de travail de Cécile ⏰. Le site, hébergé chez OVH et mis en page avec Thrive Architect, reste à l'identique : rien à migrer, la mise en page des pages continue comme aujourd'hui.

```mermaid
flowchart LR
    subgraph hub["🤖 Hub d'automatisation + agent IA (Activepieces)"]
        h(("⚙️"))
    end
    site["🌐 Site"] & foto["📋 Fotostudio"] & excel["📊 Excel"] & kpi["📈 KPI"] & metr["🗓️ Metricool"] & ia["🤖 Claude"] --- hub
```

### 👍 Points forts

- ⚡ **Rapide** : pas de développement lourd, pas de migration, premier bénéfice en quelques semaines.
- ↩️ **Réversible** : chaque automatisation peut être arrêtée sans rien casser.
- 🛟 **Peu risqué** : les outils qui fonctionnent restent en l'état.
- 📈 **Le KPI existant continue de servir** de référentiel de suivi.
- 🧱 **Progressif** : on commence par les flux les plus pénibles (demandes, compta).
- 🔌 **Connecteurs MCP déjà disponibles** pour Fotostudio et le site WordPress : l'interconnexion n'attend que le hub.

### 👎 Points faibles

- 🔀 **La fragmentation reste** : les données restent réparties entre plusieurs [SaaS](glossaire.md#saas), pas de source de vérité unique.
- 🚧 **Réseaux sociaux restrictifs** : les API d'Instagram/Facebook/Pinterest limitent la publication automatique — Metricool reste indispensable. Et les connecteurs MCP de Fotostudio et WordPress doivent être maintenus au fil des évolutions des outils.
- 💸 **Les abonnements restent**, et s'ajoute l'hébergement (Activepieces est gratuit).
- 🔧 **Maintenance continue** : les scénarios cassent quand un outil tiers évolue.
- ⌨️ **La ressaisie est réduite, pas éliminée**.

### 💶 Estimations

| Élément | Estimation |
|---|---|
| ⏱️ Durée | **2 à 3 mois** à temps partiel (≈ 120 à 200 h de chantier, rythme limité par le guidage et la validation) |
| 💰 Coût de réalisation (dépense réelle) | **≈ 150 à 400 €** : Claude Pro ~65 € sur la période (jusqu'à ~300 € avec un abonnement supérieur si nécessaire) + VPS et domaine ≈ 100 € |
| 🧑‍💼 Temps humain de guidage | ≈ 40 à 70 h (Cécile + Jérémy), valorisés ≈ 2 000 à 3 500 € — pas une dépense |
| 🔁 Coût annuel | **≈ 900 à 1 300 €/an** (abonnements actuels conservés, Activepieces étant gratuit) |

<details>
<summary>🔎 Pour les curieux · le détail des coûts annuels de la piste A</summary>

| Poste | €/an |
|---|---|
| Fotostudio (29 €/mois) | 348 € |
| Metricool (gratuit pour 1 marque, ~20 $/mois au-delà) | 0 – 250 € |
| Canva (conservé) | ~120 € |
| Claude Pro (chat quotidien, ~21 €/mois) | ~252 € |
| API IA de l'agent automatisé (selon modèle — voir le repli tarifaire de la piste C) | ≈ 20 – 200 € |
| Activepieces auto-hébergé (gratuit, licence MIT) | 0 € |
| Hébergement du hub (VPS) | ~100 € |
| Domaine | ~15 € |
| **Total** | **≈ 900 – 1 300 €/an** |

</details>

**Concrètement pour Cécile** : moins d'allers-retours entre les outils sur les tâches répétitives, mais le tableur de bord et la vue d'ensemble n'existent toujours pas à terme.

## 🏗️ Piste B — Outil unique sur mesure avec agent IA intégré

### 💡 Le principe

On développe une application qui prend **tout** en charge : [CRM](glossaire.md#crm) et demandes, agenda et réservations, contrats et facturation, galeries clients, comptabilité micro-fiscale, KPI, publications réseaux sociaux et agent IA intégré. Le socle KPI existant (Python/[SQLite](glossaire.md#sqlite)) sert de fondation, Fotostudio et Metricool disparaissent, le site WordPress est conservé (et interconnecté, ou refondu au choix). Dans tous les cas, l'outil unique a besoin de **son propre serveur** : le serveur mutualisé OVH qui héberge aujourd'hui le site ne permet pas de l'installer à côté.

```mermaid
flowchart LR
    coeur["🏢 Outil unique<br/>CRM · agenda · galeries · compta · KPI<br/>+ 🤖 agent IA intégré"]
    site["🌐 Site WordPress"] <--> coeur
    rs["🤳👍📌 Réseaux sociaux"] <--> coeur
```

### 👍 Points forts

- 🎯 **Une seule source de vérité** : toutes les données au même endroit, cohérence garantie.
- 🚀 **Automatisation maximale** : chaque étape du [workflow](glossaire.md#workflow) s'enchaîne dans un seul outil, piloté par l'IA.
- 💸 **Coût récurrent minimal** : plus de Fotostudio ni de Metricool — il reste l'hébergement, le stockage et l'IA.
- 🤝 **Parfaitement adapté** au régime micro-entreprise et aux besoins exacts de Cécile (zéro fonctionnalité inutile).
- 🔐 **Données maîtrisées** : export, sauvegardes, réversibilité totale, socle KPI déjà éprouvé.

### 👎 Points faibles

- 🏋️ **Périmètre énorme** : reconstruire CRM, agenda, galeries, facturation, compta et publication = viser la parité avec un SaaS métier.
- 🐌 **Long avant le premier bénéfice** : l'outillage actuel doit tourner en parallèle pendant tout le développement.
- 🔧 **Toute la maintenance** (correctifs, sauvegardes, sécurité, [RGPD](glossaire.md#rgpd), stockage des galeries) repose sur l'entreprise.
- 🚧 **Limites des API réseaux sociaux** : Metricool pourrait devoir être conservé malgré tout.
- ⚠️ **Risque de sous-estimation** : c'est le scénario le plus coûteux du projet.
- 🌐 **Site vitrine sur serveur mutualisé OVH** : l'outil unique devra avoir son propre hébergement (VPS ou serveur dédié) ; et si le site est refondu, il faudra reconstituer les pages composées avec Thrive Architect.
- ⚖️ **Normes légales de facturation à respecter** : en micro-entreprise, Cécile est soumise à des obligations précises — mentions obligatoires sur chaque facture, numérotation séquentielle sans trou, TVA en franchise de base, archivage légal des factures 10 ans, etc. L'outil sur mesure devra les implémenter **et les maintenir à jour** au fil des évolutions réglementaires, sous peine de non-conformité (voir le repli ci-dessous).

### 💶 Estimations

| Élément | Estimation |
|---|---|
| ⏱️ Durée | **9 à 14 mois** à temps partiel (≈ 600 à 900 h de chantier), livré par modules : compta/KPI, demandes/CRM, agenda/galeries/facturation |
| 💰 Coût de réalisation (dépense réelle) | **≈ 500 à 1 700 €** : Claude Pro ~190 à 300 € sur la période (jusqu'à ~1 400 € avec un abonnement supérieur si nécessaire) + VPS, stockage, domaine ≈ 300 € |
| 🧑‍💼 Temps humain de guidage | ≈ 200 à 300 h (Cécile + Jérémy), valorisés ≈ 10 000 à 15 000 € — pas une dépense |
| 🔁 Coût annuel | **≈ 600 à 1 000 €/an** (hébergement + stockage + IA ; + Metricool 0-250 € si nécessaire) |

<details>
<summary>🔎 Pour les curieux · le détail des coûts annuels de la piste B</summary>

| Poste | €/an |
|---|---|
| Hébergement de l'outil unique (VPS) | ~100 € |
| Stockage des galeries (~100 Go) | ~60 € |
| API IA de l'agent intégré (selon modèle — voir le repli tarifaire de la piste C) | ≈ 20 – 150 € |
| Claude Pro (chat quotidien, ~21 €/mois) | ~252 € |
| Metricool (si conservé pour les réseaux, API restrictives) | 0 – 250 € |
| Canva (visuels, conservé) | ~120 € |
| Domaine | ~15 € |
| **Total** | **≈ 600 – 1 000 €/an** |

</details>

<details>
<summary>⚖️ Pour les curieux · les normes légales de facturation à prendre en compte (piste B)</summary>

Pour une activité en **micro-entreprise** (régime de Cécile), la facturation est encadrée :

- **Mentions obligatoires** sur chaque facture : identité de l'entreprise (nom, adresse, SIRET), numéro de facture, date, désignation des prestations, prix HT, taux de TVA applicable (ou mention « TVA non applicable, art. 293 B du CGI » en franchise de base), conditions de règlement, pénalités de retard.
- **Numérotation séquentielle** des factures, sans trou ni doublon.
- **TVA en franchise de base** tant que le chiffre d'affaires reste sous les seuils (91 900 € de ventes de marchandises / 36 800 € de prestations de services en 2026) — à surveiller et à basculer si dépassement.
- **Archivage légal** des factures pendant **10 ans**.
- **Facturation électronique** : obligation progressive de recevoir des factures électroniques (septembre 2026 pour les grandes entreprises, étendu ensuite aux TPE/micro-entreprises) — l'outil devra pouvoir importer/exporter dans un format conforme.

👉 Conséquence pour la piste B : le module facturation de l'outil sur mesure devra embarquer ces règles **et les faire évoluer** avec la réglementation, ce qui ajoute du périmètre et une responsabilité juridique.

</details>

**Concrètement pour Cécile** : l'outil rêvé à terme… mais il faudra patienter près d'un an avant de tout avoir, et en attendant le quotidien ne change pas.

## 🌿 Piste C — Mixte : cœur sur mesure + interconnexion ciblée + agent IA

### 💡 Le principe

On développe **uniquement ce que les [SaaS](glossaire.md#saas) couvrent mal** : comptabilité micro-fiscale, gestion des charges, KPI et suivi des demandes — en étendant l'outil KPI existant. Fotostudio reste pour ce qu'il fait très bien (réservations, contrats, facturation, galeries), le site WordPress reste comme vitrine. Un hub (Activepieces) et un agent IA **interchangeable** (voir l'exigence transverse 🔄) relient le tout — en s'appuyant sur les connecteurs MCP de Fotostudio et du site WordPress, et sur le flux déjà automatique Gmail → Fotostudio (chaque message client est rattaché au dossier) : les demandes du site nourrissent Fotostudio et le cœur métier, la facturation alimente la compta, les publications passent par Metricool, l'IA génère récapitulatifs, relances et contenus. Les **tâches planifiées** (envois de mails, relances, planning de travail) sont confiées au hub ⏰.

```mermaid
flowchart LR
    coeur["🏢 Cœur métier sur mesure<br/>compta · charges · KPI · demandes<br/>(socle KPI existant)"]
    hub(("🤖 Hub + agent IA"))
    site["🌐 Site"] --> hub
    hub --> foto["📋 Fotostudio<br/>RDV · contrats · factures · galeries"]
    foto --> hub
    hub --> coeur
    coeur --> metr["🗓️ Metricool"] --> rs["🤳👍📌 Réseaux"]
    hub --> ia["🤖 Claude"]
```

### 👍 Points forts

- ✂️ **Supprime la double saisie là où elle coûte le plus** (compta, charges, suivi) sans réinventer Fotostudio.
- ♻️ **Tire parti de l'existant** : socle KPI déjà développé, Fotostudio, site WordPress — les investissements sont préservés.
- 🧱 **Livrable par étapes** : chaque étape apporte un bénéfice immédiat, pas besoin d'attendre la fin pour gagner du temps.
- 🤖 **Automatisation forte sans dépendre d'API fragiles** : les flux critiques (compta, KPI) sont internes à l'outil.
- 🚪 **Porte ouverte vers la piste B** : si Fotostudio ou Metricool ne conviennent plus, leurs modules peuvent être ajoutés au cœur métier plus tard.

### 👎 Points faibles

- 🔗 **Dépendance maintenue** envers Fotostudio et Metricool (abonnements conservés, tarifs subis).
- 🏗️ **Architecture en trois briques** (cœur, hub, IA) plus complexe à maintenir qu'un outil unique.
- 🔌 **Connecteurs à maintenir** : les échanges Fotostudio ↔ cœur métier s'appuieront en priorité sur le connecteur MCP de Fotostudio (à défaut : exports [CSV](glossaire.md#csv), [webhooks](glossaire.md#webhook)) — ces connecteurs doivent suivre les évolutions des outils.
- 🔄 **Cohérence des données** à surveiller entre le cœur et Fotostudio.

### 💶 Estimations

| Élément | Estimation |
|---|---|
| ⏱️ Durée | **5 à 8 mois** à temps partiel (≈ 300 à 450 h de chantier), par étapes : compta/charges (mois 1-2), KPI et demandes (mois 3-4), hub + IA (mois 5-6), rodage (mois 7-8) |
| 💰 Coût de réalisation (dépense réelle) | **≈ 250 à 950 €** : Claude Pro ~105 à 170 € sur la période (jusqu'à ~800 € avec un abonnement supérieur si nécessaire) + VPS et domaine ≈ 150 € |
| 🧑‍💼 Temps humain de guidage | ≈ 100 à 150 h (Cécile + Jérémy), valorisés ≈ 5 000 à 7 500 € — pas une dépense |
| 🔁 Coût annuel | **≈ 750 à 1 400 €/an** (Fotostudio + Metricool + IA + hébergement + Canva + domaine) |

**Concrètement pour Cécile** : la compta et le suivi se font dans un outil fait pour elle dès le mois 2, les demandes arrivent toutes seules, les récapitulatifs tombent chaque semaine — et le reste continue de fonctionner comme aujourd'hui.

<details>
<summary>🔎 Pour les curieux · le détail des coûts annuels de la piste C</summary>

| Poste | €/an |
|---|---|
| Fotostudio (29 €/mois) | 348 € |
| Metricool (gratuit pour 1 marque, ~20 $/mois au-delà) | 0 – 250 € |
| Activepieces auto-hébergé (gratuit, licence MIT) | 0 € |
| API IA (selon modèle et usage — voir repli ci-dessous) | ≈ 20 – 400 € |
| Hébergement du cœur métier (VPS) | ~100 € |
| Canva (conservé) | ~120 € |
| Domaine | ~15 € |
| **Total** | **≈ 750 – 1 400 €/an** |

</details>

<details>
<summary>🔎 Pour les curieux · abonnement « chat » vs API agent : les tarifs de décembre 2026</summary>

Deux façons de payer un même modèle d'IA :

| | 💬 Abonnement « chat » | 🔌 API agent |
|---|---|---|
| **Quoi ?** | L'interface conversationnelle, pour discuter à la main | L'appel programmatique qui fait tourner l'agent IA en arrière-plan |
| **Facturation** | Forfait mensuel fixe | À la consommation, au [token](glossaire.md#token) (~4 caractères) |
| **Qui l'utilise ici ?** | Cécile, au quotidien | Le hub Activepieces (mails, relances, récapitulatifs automatiques) |

**Abonnements « chat » (déc. 2026)** : Mistral Le Chat Pro **14,99 €/mois** · Claude Pro ~20 $/mois (≈ 18–21 €) · ChatGPT Plus ~20 $ (≈ 22–23 €) · Gemini Advanced 21,99 €/mois.

**API agent, par million de tokens (déc. 2026)** :

| Modèle | Input | Output | Coût estimé pour l'usage prévu (piste C) |
|---|---|---|---|
| Claude Haiku 5.5 | 0,10 $ | 0,50 $ | ≈ 1 €/an |
| Mistral Small 4 | 0,15 $ | 0,60 $ | ≈ 1 €/an |
| GPT-4o-mini | 0,15 $ | 0,60 $ | ≈ 1 €/an |
| Gemini 3.1 Flash-Lite | 0,25 $ | 1,50 $ | ≈ 5 €/an |
| Mistral Large 3 | 0,50 $ | 1,50 $ | ≈ 6 €/an |
| Claude Sonnet 5.5 | 2 $ | 10 $ | ≈ 35 €/an |
| GPT-5 / Gemini 2.5 Pro | 1,25–2 $ | 10 $ | ≈ 35 €/an |
| Claude Opus 5.5 | 4 $ | 20 $ | ≈ 70 €/an |

> Batch API (−50 % chez OpenAI et Anthropic) pour les traitements non urgents. Hypothèse de volume : ~100 tâches automatisées/mois (mails, relances, résumés), soit ~3 M de tokens/an.

**💡 Conseil prix** : pour l'agent automatisé de la piste C (tâches simples et récurrentes), un **modèle léger suffit largement** — Claude Haiku 5.5 ou Mistral Small 4 coûtent environ 1 €/an à l'usage prévu. Les modèles premium (Sonnet, Opus, GPT-5, Gemini Pro) sont réservés aux tâches complexes. Grâce à l'[agent IA interchangeable](glossaire.md#agent-ia) (exigence transverse 🔄), on branche le modèle le plus économique derrière la même interface, sans rien réécrire : le poste « API IA » ci-dessus est donc une **marge haute** ; avec un modèle léger, il descend à ~20–50 €/an même à usage soutenu.

</details>

## 📊 Comparatif synthétique

```mermaid
xychart-beta
    title "Temps humain de guidage valorisé (milliers d'€, médian)"
    x-axis ["A Interconnexion", "B Outil unique", "C Mixte"]
    y-axis "k€" 0 --> 16
    bar [2.75, 12.5, 6.25]
```

| Critère | 🧩 A | 🏗️ B | 🌿 C |
|---|---|---|---|
| ⏱️ Durée de réalisation | 2 à 3 mois | 9 à 14 mois | 5 à 8 mois |
| 💰 Coût de réalisation (dépense réelle) | 150 – 400 € | 500 – 1 700 € | 250 – 950 € |
| 🧑‍💼 Temps humain de guidage (valorisé) | 2 – 3,5 k€ | 10 – 15 k€ | 5 – 7,5 k€ |
| 🔁 Coût annuel | 900 – 1 300 € | 600 – 1 000 € | 750 – 1 400 € |

💡 **Option serveur à domicile** 🏠 : si l'hébergement se fait sur un **serveur dédié à domicile** (auto-hébergé, probablement sous Linux), retrancher ~100 à 300 €/an de location VPS sur les trois pistes (seule l'électricité ~30-60 €/an reste), en échange d'une maintenance et de sauvegardes à assumer soi-même.
| 🤖 Automatisation du workflow | Bonne sur les flux métier (MCP), limitée réseaux sociaux | Maximale | Forte sur les flux critiques |
| 🎯 [Source de vérité unique](glossaire.md#source-verite) | Non | Oui | Partielle (cœur + Fotostudio) |
| ⚠️ Risque de réalisation | Faible | Élevé (périmètre) | Moyen |
| ↩️ Réversibilité / progressivité | Très bonne | Faible (tout ou rien) | Bonne (par étapes) |
| 🔗 Dépendance aux SaaS tiers | Forte | Faible | Moyenne |

## 🎁 Conclusion et recommandation

- 🏗️ **La piste B** est la cible rêvée à long terme… mais son coût et son délai la rendent imprudente comme premier chantier pour une entreprise unipersonnelle.
- 🧩 **La piste A** améliore vite le quotidien — et les connecteurs MCP de Fotostudio et du site la facilitent — mais elle laisse la fragmentation intacte et reste limitée par les API réseaux sociaux.
- 🌿 **La piste C est recommandée** ✅ : l'effort se concentre là où la valeur est la plus haute (compta, KPI, demandes — sur la base de l'outil KPI existant), l'essentiel de la double saisie disparaît, l'agent IA et le hub automatisent le workflow, et une porte reste ouverte vers la piste B si Fotostudio ou Metricool cessent de convenir.

> 📋 **Prochaine étape** : le cahier des charges (versionné `AAAAMMJJTHHMM`) précisera le périmètre retenu sur la base de cette recommandation.
