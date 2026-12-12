# 🔄 Migration de la piste C vers la piste B — délais, coûts et jalons

> Document de planification du passage de la solution **C (mixte)** à la solution **B (outil unique sur mesure)**.
> Date : 12/12/2026
> 📖 Un mot un peu technique qui coince ? Tous les termes sont décryptés dans le [glossaire](glossaire.md).

## 🎯 Pourquoi ce document ?

L'[étude technique](etude-technique.md) recommande la **piste C** comme premier chantier : cœur métier sur mesure (compta, charges, [KPI](glossaire.md#kpi), demandes) + Fotostudio conservé + hub et [agent IA](glossaire.md#agent-ia) pour relier le tout. Mais la **piste B** (outil unique) reste la cible à long terme : une seule [source de vérité unique](glossaire.md#source-verite), zéro dépendance aux [SaaS](glossaire.md#saas) tiers.

Ce document répond à la question : **« Si on a déjà la piste C, combien ça coûte et combien de temps pour aller jusqu'à la piste B ? »** 🤔

## 🧭 D'où part-on, où va-t-on ?

```mermaid
flowchart LR
    subgraph C["🌿 Piste C — point de départ"]
        coeurC["🏢 Cœur métier<br/>compta · charges · KPI · demandes"]
        hubC(("🤖 Hub + agent IA"))
        fotoC["📋 Fotostudio"]
        metrC["🗓️ Metricool"]
    end
    subgraph B["🏗️ Piste B — arrivée"]
        coeurB["🏢 Outil unique<br/>CRM · agenda · galeries · contrats · facturation<br/>compta · charges · KPI · demandes<br/>+ 🤖 agent IA intégré"]
    end
    C -->|"migration"| B
    fotoC -.->|"remplacé par"| coeurB
    metrC -.->|"remplacé par"| coeurB
```

**Ce qui est déjà en place avec C et qu'on conserve** ✅ : compta, charges, KPI, suivi des demandes, hub Activepieces, agent IA interchangeable, site WordPress.

**Ce qu'il faut ajouter pour atteindre B** 🆕 : CRM complet, agenda et réservations, contrats et facturation, galeries clients, publication réseaux sociaux.

## 📦 Le périmètre du chantier C → B

| Module à développer | Remplace | Priorité | Pourquoi |
|---|---|---|---|
| 🗂️ **CRM clients** | Fotostudio (CRM) | 🔴 Haute | Centraliser l'historique client dans l'outil unique |
| 🗓️ **Agenda & réservations** | Fotostudio (calendrier) | 🔴 Haute | Planifier les séances sans quitter l'outil |
| 📝 **Contrats & facturation** | Fotostudio (facturation) | 🔴 Haute | Générer contrats et factures depuis le cœur métier |
| 🖼️ **Galeries clients** | Fotostudio (galeries) | 🟡 Moyenne | Livrer les photos via l'outil unique (stockage à prévoir) |
| 📣 **Publications réseaux sociaux** | Metricool | 🟢 Basse | Limite des [API](glossaire.md#api) — Metricool peut rester en appoint |

<details>
<summary>🔎 Pour les curieux · ce qui est réutilisé tel quel du chantier C</summary>

- Le **socle technique** (Python / [SQLite](glossaire.md#sqlite)) du cœur métier est la fondation — on ajoute des tables et des écrans, on ne repart pas de zéro.
- Le **hub Activepieces** et l'**agent IA interchangeable** restent : ils continuent de faire le lien avec le site WordPress, Gmail et les tâches planifiées.
- La **logique compta / KPI / demandes** développée en C est conservée intégralement.
- L'**hébergement** (VPS ou serveur à domicile) est le même — seul le stockage des galeries peut demander plus d'espace.

</details>

## 🏁 Les jalons du chantier

Le passage de C à B se découpe en **5 jalons**, livrés par ordre de valeur pour Cécile :

```mermaid
gantt
    title Planning indicatif C → B (mois après fin de la piste C)
    dateFormat YYYY-MM
    axisFormat %s
    section 🔴 Jalon 1 — CRM
    Migration historique Fotostudio    :a1, 2027-01, 4w
    Fiches clients enrichies           :a2, after a1, 3w
    section 🔴 Jalon 2 — Agenda
    Calendrier des séances             :b1, after a2, 3w
    Réservations en ligne              :b2, after b1, 3w
    section 🔴 Jalon 3 — Contrats & facturation
    Modèles de contrats                :c1, after b2, 3w
    Génération factures + suivi paiements :c2, after c1, 3w
    section 🟡 Jalon 4 — Galeries
    Stockage & livraison photos        :d1, after c2, 4w
    Accès client sécurisé              :d2, after d1, 2w
    section 🟢 Jalon 5 — Réseaux sociaux
    Planification publications         :e1, after d2, 3w
    Statistiques d'audience             :e2, after e1, 2w
    section 🏁 Clôture
    Arrêt Fotostudio & Metricool       :milestone, after e2, 0d
```

| Jalon | Contenu | Durée estimée | Cumul |
|---|---|---|---|
| 🏁 **J1 — CRM clients** | Import de l'historique Fotostudio, fiches clients enrichies (demandes, séances, achats) dans l'outil unique | 6 à 7 semaines | ~1,5 mois |
| 🏁 **J2 — Agenda & réservations** | Calendrier des séances, réservations en ligne, rappels automatiques | 5 à 6 semaines | ~3 mois |
| 🏁 **J3 — Contrats & facturation** | Modèles de contrats personnalisables, génération et envoi des factures, suivi des paiements | 5 à 6 semaines | ~4,5 mois |
| 🏁 **J4 — Galeries clients** | Stockage sécurisé des photos, galeries privatives, livraison aux clients | 5 à 6 semaines | ~6 mois |
| 🏁 **J5 — Réseaux sociaux** | Planification des publications, statistiques (Metricool peut rester en appoint si les API limitent) | 4 à 5 semaines | ~7 mois |
| 🏁 **Clôture** | Migration définitive, arrêt des abonnements Fotostudio et Metricool, recette finale | 1 semaine | **~7 à 8 mois** |

## ⏱️ Délai global estimé

| Scénario | Durée | Détail |
|---|---|---|
| 🐇 **Rapide** | **5 à 6 mois** à temps partiel | Jalon 5 (réseaux sociaux) laissé de côté, Metricool conservé en appoint |
| 🚶 **Nominal** | **7 à 8 mois** à temps partiel | Les 5 jalons sont réalisés, arrêt de Fotostudio ; Metricool peut rester si les API l'imposent |
| 🐢 **Prudent** | **9 à 10 mois** à temps partiel | Marge pour les imprévus (galeries volumineuses, ajustements CRM) |

> 💡 **Rythme de travail** : temps partiel, 1 à 2 jours par semaine de guidage par Cécile (validation), comme pour la piste C. L'activité photo continue pendant tout le chantier.

## 💶 Coûts estimés

### Coût de réalisation (dépense réelle)

| Poste | Estimation |
|---|---|
| 🤖 Abonnement agent IA (Claude Pro ~21 €/mois, ou supérieur ~100 €/mois si besoin) | **≈ 150 à 800 €** sur la période |
| ☁️ Infrastructure (VPS, stockage galeries, domaine) | **≈ 150 à 250 €** |
| **Total dépense réelle** | **≈ 300 à 1 050 €** |

### Temps humain de guidage (valorisé à titre indicatif, pas une dépense)

| Profil | Estimation |
|---|---|
| 🧑‍💼 Cécile + Jérémy | **≈ 80 à 140 h** de guidage, tests et validation, valorisés ≈ **4 000 à 7 000 €** |

### Coût annuel après migration (vs piste C)

| Poste | Piste C (avant) | Piste B (après) | Économie |
|---|---|---|---|
| Fotostudio | 348 €/an | 0 € | **−348 €** |
| Metricool | 0 – 250 €/an | 0 – 250 €/an (si conservé) | 0 à −250 € |
| Hébergement + stockage + IA | ~550 – 900 €/an | ~600 – 1 000 €/an | +50 à +100 € |
| Canva + domaine | ~135 €/an | ~135 €/an | = |
| **Total annuel** | **≈ 750 – 1 400 €/an** | **≈ 600 – 1 000 €/an** | **−300 à −600 €/an** |

> 💡 **Point d'équilibre** : la migration C → B est « rentabilisée » en **2 à 3 ans** rien que sur les abonnements économisés, sans compter le gain de temps au quotidien.

### Marge d'incertitude

Toutes les estimations sont données à **±30 %**, comme pour l'étude technique. Le coût annuel dépend de l'usage réel (stockage des galeries, volume d'appels à l'agent IA).

## ⚠️ Risques et points d'attention

| Risque | Niveau | Comment on le gère |
|---|---|---|
| 🖼️ **Stockage des galeries** : les photos prennent beaucoup de place | 🟡 Moyen | Prévoir un stockage adapté (VPS avec disque conséquent, ou stockage objet type S3 ~5-10 €/mois pour 100 Go) |
| 🔄 **Migration des données Fotostudio** : export complet et fidèle de l'historique | 🟡 Moyen | Le connecteur [MCP](glossaire.md#mcp) de Fotostudio facilite l'export ; prévoir un import CSV de secours (voir [CSV](glossaire.md#csv)) |
| 🔒 **RGPD et galeries clients** : accès sécurisé, durée de conservation | 🔴 À ne pas négliger | Comptes clients individuels, mots de passe, [RGPD](glossaire.md#rgpd) : droit à l'effacement, information des clients |
| 📣 **API réseaux sociaux restrictives** | 🟡 Moyen | Le jalon 5 est optionnel — Metricool peut rester en appoint pour la publication automatique |
| 🐌 **Sous-estimation du périmètre** | 🟡 Moyen | C'est le risque identifié de la piste B dans l'étude technique ; d'où la livraison par jalons avec validation à chaque étape |
| 🧑‍💻 **Disponibilité de Cécile** pour valider | 🟢 Faible | Rythme à temps partiel déjà intégré dans les estimations |

## 🎁 Concrètement pour Cécile

- 📅 **Dans 7 à 8 mois** après la fin de la piste C, Fotostudio n'est plus nécessaire : tout se passe dans l'outil unique.
- 💰 **Dès la fin de la migration**, entre 300 et 600 € d'abonnements économisés chaque année.
- 🧘 **Pendant le chantier**, rien ne change dans le quotidien : Fotostudio et Metricool continuent de fonctionner, les nouveaux modules arrivent un par un et sont testés avant de remplacer l'ancien outil.
- 🚪 **À chaque jalon**, tu valides avant de passer au suivant : si un module ne convient pas, on ajuste sans tout remettre en cause.
- 🤖 **L'agent IA et le hub** continuent de tourner comme aujourd'hui : la migration ne touche pas à l'automatisation déjà en place.

## 🔗 Voir aussi

- [Étude technique — les trois pistes](etude-technique.md) : d'où viennent les estimations de B et C
- [État des lieux](etat-des-lieux.md) : le constat de départ
- [Glossaire](glossaire.md) : tous les termes techniques expliqués
