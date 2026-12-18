// Pipeline des demandes (F03) : glisser-déposer HTML5 natif entre colonnes.
// En cas d'échec de l'enregistrement, la carte revient à sa place d'origine.
(function () {
  "use strict";
  const pipeline = document.getElementById("pipeline");
  const bandeau = document.getElementById("message-pipeline");
  if (!pipeline) return;
  let carteDeplacee = null;
  let origine = null;
  let suivante = null;

  function afficherErreur(texte) {
    bandeau.textContent = "⚠️ " + texte;
    bandeau.hidden = false;
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function rafraichirColonnes() {
    pipeline.querySelectorAll(".colonne").forEach(function (colonne) {
      const nombre = colonne.querySelectorAll(".carte-demande").length;
      colonne.querySelector(".compteur").textContent = nombre;
      colonne.querySelector(".vide-colonne").hidden = nombre > 0;
    });
  }

  function remettreEnPlace(carte, conteneur, voisine) {
    conteneur.insertBefore(carte, voisine && voisine.parentNode === conteneur ? voisine : conteneur.querySelector(".vide-colonne"));
    rafraichirColonnes();
  }

  pipeline.addEventListener("dragstart", function (e) {
    const carte = e.target.closest(".carte-demande");
    if (!carte) return;
    carteDeplacee = carte;
    origine = carte.parentNode;
    suivante = carte.nextElementSibling;
    carte.classList.add("en-deplacement");
    e.dataTransfer.effectAllowed = "move";
    e.dataTransfer.setData("text/plain", carte.dataset.id);
  });

  pipeline.addEventListener("dragend", function () {
    if (carteDeplacee) carteDeplacee.classList.remove("en-deplacement");
    pipeline.querySelectorAll(".colonne.survol").forEach(function (c) { c.classList.remove("survol"); });
  });

  pipeline.addEventListener("dragover", function (e) {
    const colonne = e.target.closest(".colonne");
    if (!colonne || !carteDeplacee) return;
    e.preventDefault();
    e.dataTransfer.dropEffect = "move";
    pipeline.querySelectorAll(".colonne.survol").forEach(function (c) { if (c !== colonne) c.classList.remove("survol"); });
    colonne.classList.add("survol");
  });

  pipeline.addEventListener("drop", function (e) {
    const colonne = e.target.closest(".colonne");
    if (!colonne || !carteDeplacee) return;
    e.preventDefault();
    colonne.classList.remove("survol");
    const carte = carteDeplacee;
    const ancienStatut = carte.dataset.statut;
    const nouveauStatut = colonne.dataset.statut;
    carteDeplacee = null;
    if (nouveauStatut === ancienStatut) return;
    const depart = origine, voisine = suivante;
    const cible = colonne.querySelector(".cartes");
    cible.insertBefore(carte, cible.firstChild);
    rafraichirColonnes();
    fetch("/demandes/" + carte.dataset.id + "/statut", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      credentials: "same-origin",
      body: JSON.stringify({ statut: nouveauStatut })
    }).then(function (reponse) {
      return reponse.json().catch(function () { return {}; }).then(function (corps) {
        if (!reponse.ok) throw new Error(corps.detail || "Le changement d'étape n'a pas pu être enregistré.");
        carte.dataset.statut = nouveauStatut;
        bandeau.hidden = true;
        // Les flèches ◀ ▶ dépendent de la colonne : on recharge pour les remettre à jour.
        window.location.reload();
      });
    }).catch(function (erreur) {
      remettreEnPlace(carte, depart, voisine);
      afficherErreur((erreur && erreur.message && erreur.message !== "Failed to fetch")
        ? erreur.message
        : "Clarke ne répond pas : la carte a été remise à sa place.");
    });
  });
})();
