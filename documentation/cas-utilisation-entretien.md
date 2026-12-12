# 🎤 Recueil des cas d'utilisation — guide d'entretien avec Cécile

> Document à remplir avec Cécile, pour recenser les **cas d'utilisation minimaux** à satisfaire par la future solution.
> Date : 12/12/2026
> 📖 Un mot un peu technique qui coince ? Tous les termes sont décryptés dans le [glossaire](glossaire.md).

## 🎯 Pourquoi ce document

Avant de rédiger la proposition technique détaillée, on veut partir de la **réalité du quotidien de Cécile**, pas d'une liste de fonctionnalités imaginées. Ce document sert de support d'entretien : on le remplit **avec elle**, moment de métier par moment de métier.

Chaque fiche remplie donnera directement un **cas d'utilisation minimal** : nom, déclencheur, étapes, résultat attendu, exceptions, priorité. Les priorités formeront ensuite le socle « minimal satisfaisable » de la proposition technique ✨.

## 🗣️ Mode d'emploi — les règles d'or de l'intervieweur

1. 📅 **Une fiche = une dernière fois réelle**, datée. Pas de « en général je fais… » : les habitudes déclarées sont idéalisées, les souvenirs précis sont fiables.
2. ✍️ Noter les **verbatim** : les mots de Cécile serviront de critères d'acceptation (« je ne veux plus jamais retaper un prix »).
3. 🙅 **Ne pas parler solution** : si elle propose des fonctionnalités, traduire en « quel problème ça résoudrait ? » et remplir la fiche.
4. ⏱️ Viser **45 à 90 minutes par session**, 2-3 sessions plutôt qu'un marathon.
5. 🌪️ Creuser les **exceptions** : c'est là que se cachent les vrais besoins (annulation, impayé, météo, client injoignable…).

## 🌤️ Échauffement (10 min) — poser le terrain

👉 Les questions d'échauffement à poser en début de première session sont dans leur propre fiche : [fiches-cas-utilisation/echauffement.md](fiches-cas-utilisation/echauffement.md).

## 🃏 La fiche type

Pour chaque moment du métier, on remplit la même fiche :

| Champ | Question à poser | Réponse de Cécile |
|---|---|---|
| 🎬 Déclencheur | « Qu'est-ce qui fait que ce moment commence ? » | *…* |
| 🛤️ Aujourd'hui, concrètement | « Raconte-moi la dernière fois, étape par étape, en nommant les outils » | *…* |
| 😩 Ce qui coince | « Dans ces étapes, c'est quoi le plus pénible ? Le plus risqué ? » | *…* |
| ✅ Version minimale satisfaisante | « C'est réglé si… » (une phrase, pas une fonctionnalité) | *…* |
| 🤖 Ce qui devrait se faire tout seul | « Là, tu voudrais que ça se fasse sans toi, c'est quoi ? » | *…* |
| 📊 Fréquence & volume | « Combien de fois par jour / semaine / mois ? Y a-t-il une saisonnalité ? » | *…* |
| 🖥️📱 Où ça se passe | Sur le Mac, l'iPhone, ou les deux ? | *…* |
| 🌪️ Exceptions | « Et quand ça se passe mal ? » | *…* |
| 🏷️ Priorité | **S** indispensable (bloquant) / **C** important / **W** souhaitable / **Won't** hors périmètre v1 | *…* |

<details>
<summary>🔎 Pour les curieux · pourquoi ces champs précisément</summary>

- **Déclencheur + étapes** : c'est la trame du cas d'usage (qui démarre quoi, dans quel ordre).
- **Ce qui coince + version minimale** : c'est le critère d'acceptation du cas d'usage, formulé dans ses mots.
- **Fréquence** : un cas fréquent et pénible vaut plus qu'un cas rare et grave — c'est ce qui ordonnera le planning.
- **Où ça se passe** : les machines de Cécile sont Apple (Mac Studio M2, iPhone 16 Pro) ; savoir si un cas est nomade ou au bureau oriente l'interface.
- **Exceptions** : elles révèlent les règles de gestion (acompte, délai, relance) qui doivent être écrites dans le cahier des charges.
- **Priorité** : le classement S/C/W/Won't (méthode MoSCoW) découpera directement le projet en « socle minimal » puis « feuille de route ».

</details>

## 🧭 Les moments du métier à couvrir

Les moments A à G s'enchaînent dans le [workflow](glossaire.md#workflow) ; les moments H à L sont transversaux mais se traitent avec la même fiche :

```mermaid
flowchart LR
    A["A · Attirer<br/>réseaux · vitrine"] --> B["B · Demande entrante<br/>site · réseau · bouche-à-oreille · bon cadeau"]
    B --> C["C · Qualifier · devis · RDV"]
    C --> D["D · Contrat · acompte"]
    D --> E["E · Séance<br/>préparation · déplacement"]
    E --> F["F · Post-traitement · galerie<br/>livraison · choix photos"]
    F --> G["G · Facturation · paiement<br/>relances"]
    H["H · Compta · charges · déclarations"]
    I["I · Fidélisation<br/>relances · anniversaires · newsletter"]
    J["J · Photographie artistique<br/>collections · expositions · ventes"]
    K["K · Pilotage · KPI"]
    L["L · Tâches récurrentes & planifiées"]
```

### 🗂️ Les fiches à remplir (une par page)

Chaque moment du métier a sa **fiche à part**, plus pratique à remplir pendant l'entretien :

| Fiche | Moment | Lien |
|---|---|---|
| A | Attirer — réseaux sociaux, vitrine | [fiche-a](fiches-cas-utilisation/fiche-a.md) |
| B | Demande entrante | [fiche-b](fiches-cas-utilisation/fiche-b.md) |
| C | Qualifier, devis, rendez-vous | [fiche-c](fiches-cas-utilisation/fiche-c.md) |
| D | Contrat et acompte | [fiche-d](fiches-cas-utilisation/fiche-d.md) |
| E | Séance — préparation, déplacement | [fiche-e](fiches-cas-utilisation/fiche-e.md) |
| F | Post-traitement et galerie | [fiche-f](fiches-cas-utilisation/fiche-f.md) |
| G | Facturation et paiement — relances, impayés | [fiche-g](fiches-cas-utilisation/fiche-g.md) |
| H | Comptabilité, charges, déclarations | [fiche-h](fiches-cas-utilisation/fiche-h.md) |
| I | Fidélisation — relances, anniversaires, newsletter | [fiche-i](fiches-cas-utilisation/fiche-i.md) |
| J | Photographie artistique — collections, expositions, ventes | [fiche-j](fiches-cas-utilisation/fiche-j.md) |
| K | Pilotage et [KPI](glossaire.md#kpi) | [fiche-k](fiches-cas-utilisation/fiche-k.md) |
| L | Tâches récurrentes et planifiées | [fiche-l](fiches-cas-utilisation/fiche-l.md) |

> 📚 Toutes les fiches sont indexées dans [fiches-cas-utilisation/index.md](fiches-cas-utilisation/index.md).

## 🧰 Questions transverses (en fin d'entretien)

👉 Les questions transverses (anti-buts, notifications, données, saisonnalité) sont dans leur propre fiche : [fiches-cas-utilisation/questions-transverses.md](fiches-cas-utilisation/questions-transverses.md).

## 📦 Ce qu'on fera des fiches remplies

1. Chaque fiche devient un **cas d'usage minimal** : nom, acteur, déclencheur, étapes, résultat attendu, exceptions, priorité.
2. Les cas priorisés **S** forment le **socle « minimal satisfaisable »** de la proposition technique.
3. Les cas **C** et **W** deviennent la **feuille de route** ; les **Won't** délimitent le périmètre exclu du cahier des charges.
4. Les verbatim deviennent des **critères d'acceptation**, et la saisonnalité structure le **planning de réalisation** 🚀.
