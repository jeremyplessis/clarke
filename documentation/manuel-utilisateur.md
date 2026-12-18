# 📘 Manuel utilisateur de Clarke

> Le mode d'emploi de Clarke au quotidien, écrit pour Cécile. Il grandit à chaque nouvelle étape.
> 📖 Un mot un peu technique qui coince ? Direction le [glossaire](glossaire.md).

## 🚀 Ouvrir Clarke

1. Dans le Finder, ouvre le dossier **Clarke**.
2. Double-clique sur **`Clarke.command`**. Une fenêtre noire (le Terminal) s'ouvre : c'est normal, c'est le moteur de Clarke. **Laisse-la ouverte** tant que tu utilises Clarke.
3. Après quelques secondes, ton navigateur s'ouvre tout seul sur Clarke.

> 💡 La toute première fois, l'ouverture peut prendre une minute : Clarke s'installe.
> 🍎 Si macOS te dit qu'il ne peut pas vérifier le développeur : fais un **clic droit** sur `Clarke.command` → **Ouvrir** → **Ouvrir**. Il ne le redemandera plus.

## 🔑 Ton mot de passe

- **Première visite** : Clarke te demande de choisir ton mot de passe (au moins 10 caractères), puis de le retaper.
- **Les fois suivantes** : tu tapes simplement ton mot de passe.
- Tu restes connectée 12 heures. Le lien **Se déconnecter** (en haut à droite) ferme ta session.

## 🏠 La page d'accueil

Pour l'instant, elle montre que les fondations sont prêtes :

| Zone | Ce que tu y vois |
|---|---|
| 📦 Les classeurs de la base | Les 8 « classeurs » où Clarke rangera tes données (clients, demandes, factures…), chacun marqué **prêt** |
| 💾 Sauvegardes | La date de la dernière sauvegarde, et un bouton pour en faire une tout de suite |

## 👥 Tes clients

Clique sur **Clients** en haut de la page.

| Je veux… | Comment |
|---|---|
| ➕ Ajouter un client | Bouton **+ Nouveau client**, remplis la fiche (seul le nom est obligatoire), puis **Créer le client** |
| 🔎 Retrouver quelqu'un | Tape un bout du nom ou du prénom dans **Rechercher un nom**, puis **Filtrer** (majuscules ou minuscules, peu importe) |
| 🎯 Trier par type ou provenance | Choisis un **Type** et/ou une **Provenance**, puis **Filtrer** ; **Tout afficher** remet la liste complète |
| 👀 Voir une fiche | Clique sur le nom : coordonnées, notes, et l'historique (demandes, séances, factures) |
| ✏️ Modifier | Sur la fiche, bouton **Modifier**, puis **Enregistrer les modifications** |
| 🗑️ Effacer | Sur la fiche, bouton **Effacer** : Clarke te dit à quoi la fiche est reliée et te demande de confirmer |

> 💡 Si une adresse e-mail est mal tapée (il manque le @, par exemple), Clarke la signale en rouge et n'enregistre rien tant que ce n'est pas corrigé.

> 🔒 **Effacer, c'est pour de vrai** (c'est le « droit à l'oubli » du [RGPD](glossaire.md#rgpd)) : les coordonnées et les messages disparaissent. Les factures et la compta, elles, sont gardées sans le nom du client, parce que la loi l'impose.

Sur iPhone, la liste se transforme en petites cartes faciles à lire 📱.

## 📥 Tes demandes

Clique sur **Demandes** en haut de la page. Tes demandes sont rangées en **5 colonnes**, comme des post-it sur un tableau :

```mermaid
flowchart LR
  A[📨 Reçue] --> B[🔍 Qualifiée] --> C[📄 Devis envoyé] --> D[✅ Acceptée]
  C --> E[❌ Refusée]
```

| Je veux… | Comment |
|---|---|
| ➕ Noter une nouvelle demande | Bouton **+ Nouvelle demande** : choisis le client, par où c'est arrivé, le type de séance si tu le connais, colle le message, puis **Créer la demande**. Depuis la fiche d'un client, le bouton **+ Nouvelle demande** le choisit pour toi |
| 🔀 Changer d'étape | Sur ordinateur, **fais glisser la carte** dans une autre colonne. Sur iPhone, utilise les flèches **◀ ▶** de la carte |
| 🎯 Ne voir que certaines demandes | Choisis **Arrivée par** et/ou **Type de séance**, puis **Filtrer** ; **Tout afficher** remet tout |
| 👀 Voir le détail | Clique sur le nom : message reçu, ta réponse, dates |
| ✏️ Modifier ou 🗑️ supprimer | Depuis le détail, boutons **Modifier** et **Supprimer** |

> 💡 Tu peux sauter des étapes : une demande peut passer directement de « Reçue » à « Refusée ».

> 📅 Quand une demande passe à **Devis envoyé**, Clarke note tout seul la date de réponse.

> 🧹 Pour garder le tableau léger, les demandes acceptées ou refusées depuis plus de 6 mois sont rangées. Un lien en bas de page permet de les revoir.

## 💾 Les sauvegardes

Tu n'as rien à faire : Clarke se sauvegarde **tout seul** à chaque ouverture si la dernière copie a plus d'un jour. Il garde un mois complet de copies, plus une copie par mois pour toujours. Le bouton **Sauvegarder maintenant** est là si tu veux être tranquille avant une grosse journée.

## 🛑 Fermer Clarke

Ferme la fenêtre noire du Terminal (ou appuie sur **Ctrl + C** dedans). Tes données restent bien au chaud.
