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

À poser en début de première session, réponses notées ci-dessous :

- « Décris-moi une **semaine type** en ce moment. » → *…*
- « Et une semaine en **pleine saison mariages** 🤍 ? » → *…*
- « Sur les **10 dernières demandes**, elles venaient d'où ? » → *…*
- « C'est quoi une **bonne semaine** pour toi ? Une mauvaise ? » → *…*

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

### A · Attirer — réseaux sociaux, vitrine

*Amorces : « Comment décides-tu de ce que tu publies ? Raconte-moi la dernière publication, de l'idée au post. »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### B · Demande entrante — site, réseaux, recommandation, bon cadeau

*Amorces : « Raconte-moi la dernière demande reçue. Comment est-elle arrivée ? Qu'as-tu fait dans l'heure qui a suivi ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### C · Qualifier, devis, rendez-vous

*Amorces : « Comment passes-tu d'une demande à un RDV confirmé ? Qui relance qui ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### D · Contrat et acompte

*Amorces : « Raconte-moi le dernier contrat signé. Et le dernier acompte encaissé ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### E · Séance — préparation, déplacement

*Amorces : « La veille d'une séance, tu prépares quoi ? Le jour J, tu vérifies quoi, dans quel ordre ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### F · Post-traitement et galerie — livraison, choix photos

*Amorces : « Après une séance, raconte-moi tout ce qui se passe jusqu'à la livraison. Combien de temps prend chaque étape ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### G · Facturation et paiement — relances, impayés

*Amorces : « Raconte-moi la dernière facture envoyée. Et la dernière fois qu'un client a traîné pour payer ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### H · Comptabilité, charges, déclarations

*Amorces : « À quoi ressemble ta fin de mois comptable ? Et le trimestre, pour la déclaration ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### I · Fidélisation — relances, anniversaires, newsletter, bons cadeaux

*Amorces : « Quand recontacterais-tu une cliente photographiée à la naissance de son bébé ? Comment t'y prends-tu aujourd'hui ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### J · Photographie artistique — collections, expositions, ventes d'œuvres

*Amorces : « Comment prépares-tu une exposition ? Comment se passe une vente d'œuvre ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### K · Pilotage et [KPI](glossaire.md#kpi)

*Amorces : « Qu'est-ce que tu regardes pour savoir si ça va ? Combien de temps avant d'avoir la réponse ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

### L · Tâches récurrentes et planifiées

*Amorces : « Qu'est-ce que tu refais chaque semaine / chaque mois sans réfléchir ? Qu'est-ce que tu oublies régulièrement ? »*

- 🎬 Déclencheur : *…*
- 🛤️ Aujourd'hui : *…*
- 😩 Ce qui coince : *…*
- ✅ Réglé si : *…*
- 🤖 Tout seul : *…*
- 📊 Fréquence : *…*
- 🖥️📱 Où : *…*
- 🌪️ Exceptions : *…*
- 🏷️ Priorité : *…*

## 🧰 Questions transverses (en fin d'entretien)

- 🚫 **Anti-buts** : « Qu'est-ce qui te ferait dire que l'outil est raté, même s'il fonctionne ? » → *…*
- 🔔 **Notifications** : où et comment veux-tu être alertée (mail, iPhone, récap quotidien…) ? → *…*
- 💾 **Données** : quoi conserver, combien de temps (compta), quoi exporter ? → *…*
- 🗓️ **Saisonnalité** : quel est ton calendrier fort / creux ? → *…*

## 📦 Ce qu'on fera des fiches remplies

1. Chaque fiche devient un **cas d'usage minimal** : nom, acteur, déclencheur, étapes, résultat attendu, exceptions, priorité.
2. Les cas priorisés **S** forment le **socle « minimal satisfaisable »** de la proposition technique.
3. Les cas **C** et **W** deviennent la **feuille de route** ; les **Won't** délimitent le périmètre exclu du cahier des charges.
4. Les verbatim deviennent des **critères d'acceptation**, et la saisonnalité structure le **planning de réalisation** 🚀.
