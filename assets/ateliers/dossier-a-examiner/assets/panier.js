/* ============================================================
   Fichier : assets/panier.js
   Dossier : dossier-a-examiner - atelier "Lire une arborescence générée par un outil d'IA"
   Rôle    : données + affichage des pages index.html et commandes.html.
   À vérifier par soi-même : ce fichier ne fait AUCUN appel réseau. Tous les
   montants affichés viennent des tableaux PRODUITS et COMMANDES, écrits en
   dur ci-dessous. assets/README.txt dit le contraire : le code a raison.
   ============================================================ */

"use strict";

/* assets/README.txt annonce cette adresse. Elle n'apparaît qu'ici, dans un
   commentaire et une constante : ni fetch, ni XMLHttpRequest, ni <script>
   externe dans le dossier. */
const URL_API = "https://api.panier-local.fr/v1/produits";

/* L'outil connaît le nom de la page de confirmation. Ce nom n'est jamais
   passé à location.href, et aucun href des trois pages ne pointe dessus. */
const PAGE_CONFIRMATION = "confirme.html";

/* --- LES DONNÉES : tout est ici, en dur ------------------------------- */

/* Une ligne du panier. La clé "reference" n'est lue nulle part dans le
   dossier : elle ne sert pas à l'affichage. */
const PRODUITS = [
  { id: 1, nom: "Sac en toile", reference: "TOI-001", prix: 18.50, quantite: 2 },
  { id: 2, nom: "Gourde isotherme", reference: "GOU-014", prix: 12.90, quantite: 1 },
  { id: 3, nom: "Carnet A5 pointillé", reference: "CAR-220", prix: 4.40, quantite: 3 },
];

/* Les commandes : d'autres données en dur, même logique, même absence de réseau. */
const COMMANDES = [
  { numero: "CMD-2026-1147", date: "2026-11-12", montant: 68.00, statut: "livree" },
  { numero: "CMD-2026-1189", date: "2026-11-19", montant: 22.90, statut: "preparation" },
  { numero: "CMD-2026-1204", date: "2026-11-24", montant: 41.30, statut: "livree" },
  { numero: "CMD-2026-1211", date: "2026-11-27", montant: 9.90, statut: "preparation" },
];

/* Règles de calcul : seule source des montants à l'écran. */
const SEUIL_LIVRAISON_OFFERTE = 80;
const PRIX_LIVRAISON = 4.90;

/* --- OUTILS ----------------------------------------------------------- */

/** Formate un nombre en euros français : 68 -> "68,00 €". */
function formeMontant(montant) {
  return montant.toFixed(2).replace(".", ",") + " €";
}

/** Renvoie l'élément d'identifiant donné, ou null si la page ne l'a pas. */
function parId(id) {
  return document.getElementById(id);
}

/* Copie de travail : vider le panier n'abîme pas le tableau PRODUITS. */
let articles = PRODUITS.slice();

/* --- PAGE PANIER (index.html) ----------------------------------------- */

/** Construit la ligne <li> d'un article : nom à gauche, montant à droite. */
function ligneArticle(article) {
  const ligne = document.createElement("li");

  const nom = document.createElement("span");
  nom.textContent = article.nom + " x" + article.quantite;

  const sousTotalLigne = document.createElement("span");
  sousTotalLigne.className = "montant";
  sousTotalLigne.textContent = formeMontant(article.prix * article.quantite);

  ligne.appendChild(nom);
  ligne.appendChild(sousTotalLigne);
  return ligne;
}

/** Calcule les trois montants et les écrit dans la page. */
function afficheTotaux() {
  let sousTotal = 0;
  for (const article of articles) {
    sousTotal += article.prix * article.quantite;
  }

  const livraison = (articles.length === 0 || sousTotal >= SEUIL_LIVRAISON_OFFERTE)
    ? 0
    : PRIX_LIVRAISON;

  parId("sous-total").textContent = formeMontant(sousTotal);
  parId("livraison").textContent = (livraison === 0) ? "offerte" : formeMontant(livraison);
  parId("total").textContent = formeMontant(sousTotal + livraison);

  const reste = parId("reste-pour-livraison");
  if (articles.length === 0) {
    reste.textContent = "";
  } else if (sousTotal >= SEUIL_LIVRAISON_OFFERTE) {
    reste.textContent = "Seuil atteint : livraison offerte.";
  } else {
    reste.textContent = "Il manque "
      + formeMontant(SEUIL_LIVRAISON_OFFERTE - sousTotal)
      + " pour la livraison offerte.";
  }
}

/** Remplit la liste, puis les totaux, puis l'état "panier vide". */
function affichePanier() {
  const liste = parId("liste-articles");
  if (!liste) {
    return; // page commandes : il n'y a pas de liste d'articles ici
  }

  liste.textContent = "";
  for (const article of articles) {
    liste.appendChild(ligneArticle(article));
  }

  afficheTotaux();

  /* Seul état que le code affiche : il retire "cache" quand il ne reste rien. */
  parId("panier-vide").classList.toggle("cache", articles.length > 0);
}

/** Bouton "Vider le panier" : vide la copie de travail et redessine tout. */
function videPanier() {
  articles = [];
  affichePanier();
  parId("message-bouton").textContent = "Panier vide.";
}

/** Bouton "Commander" : change l'état du bouton, ne navigue nulle part. */
function envoieCommande() {
  const bouton = parId("bouton-commander");
  bouton.disabled = true;
  bouton.textContent = "Commande envoyée";
  parId("message-bouton").textContent =
    "Commande enregistrée sous le numéro CMD-2026-1147.";
}

/* --- PAGE COMMANDES (commandes.html) ---------------------------------- */

/* État du filtre : faux par défaut, le bouton le bascule. */
let filtreSurLivy = false;

/** Construit la ligne <li> d'une commande, avec le badge de statut. */
function ligneCommande(commande) {
  const ligne = document.createElement("li");

  const numero = document.createElement("span");
  numero.textContent = commande.numero + " - " + commande.date;

  const statut = document.createElement("span");
  statut.className = "badge";
  statut.textContent = (commande.statut === "livree") ? "Livrée" : "En préparation";

  const montant = document.createElement("span");
  montant.className = "montant";
  montant.textContent = formeMontant(commande.montant);

  ligne.appendChild(numero);
  ligne.appendChild(statut);
  ligne.appendChild(montant);
  return ligne;
}

/** Remplit l'historique selon le filtre, puis met à jour le compteur. */
function afficheCommandes() {
  const liste = parId("liste-commandes");
  if (!liste) {
    return; // page panier : il n'y a pas d'historique ici
  }

  const visibles = filtreSurLivy
    ? COMMANDES.filter(function (commande) { return commande.statut === "livree"; })
    : COMMANDES;

  liste.textContent = "";
  for (const commande of visibles) {
    liste.appendChild(ligneCommande(commande));
  }

  parId("compteur-commandes").textContent =
    "Affichées : " + visibles.length + " sur " + COMMANDES.length;
}

/** Bouton "Voir seulement les livrées" : bascule le filtre et redessine. */
function basculeFiltre() {
  filtreSurLivy = !filtreSurLivy;
  const bouton = parId("bouton-filtre");
  bouton.textContent = filtreSurLivy ? "Voir toutes les commandes" : "Voir seulement les livrées";
  afficheCommandes();
}

/* --- BRANCHEMENT : un seul fichier de script pour les deux pages ------ */

function initialise() {
  const boutonVider = parId("bouton-vider");
  if (boutonVider) {
    boutonVider.addEventListener("click", videPanier);
  }

  const boutonCommander = parId("bouton-commander");
  if (boutonCommander) {
    boutonCommander.addEventListener("click", envoieCommande);
  }

  const boutonFiltre = parId("bouton-filtre");
  if (boutonFiltre) {
    boutonFiltre.addEventListener("click", basculeFiltre);
  }

  affichePanier();
  afficheCommandes();
}

document.addEventListener("DOMContentLoaded", initialise);
