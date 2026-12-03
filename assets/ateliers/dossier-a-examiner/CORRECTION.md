# Correction - Lire une arborescence générée par un outil d'IA

Corrigé formateur, ne pas distribuer avec l'énoncé.
Chaque citation est `chemin/fichier:ligne`, chaque numéro a été contrôlé ligne par ligne (procédure en fin de document).

## Question 1 - Quels composants se répètent ?

Réponse attendue : quatre composants sont recopiés à l'identique sur les trois pages, sans
aucun mécanisme de partage (ni gabarit, ni include, ni composant) : le bandeau, le pied de
page, la carte `.carte-produit`, le badge. Celui qui change d'apparence sans changer de nom
est `.carte-produit`.

- bandeau : `index.html:18`, `commandes.html:24`, `confirme.html:19` -> même `<header class="bandeau">`, même `<p class="logo">`, même `<nav class="nav-principale">`. Seul le lien qui porte `lien-actif` se déplace (`index.html:21`, `commandes.html:28`).
- pied de page : `index.html:59`, `commandes.html:49`, `confirme.html:43` -> même `<footer class="pied">`, même phrase.
- carte : `index.html:33`, `index.html:38`, `commandes.html:38`, `confirme.html:31` -> la class `carte-produit` sert quatre fois sur trois pages.
- badge : `index.html:40` et `confirme.html:34` l'écrivent en HTML, `assets/panier.js:150` le construit pour les commandes. Le composant est donc partagé par les deux bouts du dossier, le HTML et le JS.
- la divergence : la feuille commune pose `border-left: 4px solid var(--bleu)` à `assets/style.css:67`. `commandes.html:17` redonne la même class avec `border-left: 4px solid #67b26f`, dans un bloc `<style>` ouvert à `commandes.html:14`, donc après le `<link>` de `commandes.html:13`. À spécificité égale le dernier venu gagne : barre bleue sur le panier, barre verte sur les commandes, pour une class identique.
- rien à l'écran ne signale la surcharge. Les seuls indices sont le commentaire `commandes.html:15` et l'annotation `assets/style.css:62`.

Ce que la question enseigne : une class n'est pas un composant. Deux pages peuvent porter le
même nom et deux rendus différents, sans que personne n'informe de l'écart.

## Question 2 - D'où viennent les données ?

Réponse attendue : de deux tableaux écrits en dur dans `assets/panier.js`. Aucun appel réseau
dans le dossier. La documentation est fausse sur ce point.

- `assets/panier.js:25` ouvre `const PRODUITS = [` : les trois articles du panier, prix et quantités inclus.
- `assets/panier.js:32` ouvre `const COMMANDES = [` : les quatre commandes de l'historique, date, montant, statut.
- `assets/panier.js:80` est l'origine unique des montants : `sousTotal += article.prix * article.quantite;`.
- `assets/panier.js:83` décide la livraison : nulle si le panier est vide ou si le seuil est atteint, sinon le tarif. Le "4,90 €" n'est donc écrit nulle part en clair.
- Valeurs réellement à l'écran, produites par ces lignes : sous-total 63,10 €, livraison 4,90 €, total 68,00 €, et la phrase "Il manque 16,90 € pour la livraison offerte." qui s'écrit dans le paragraphe de `index.html:49`.
- Preuve du faux : `assets/README.txt:2` affirme que les données viennent de l'API `/v1/produits`. Cette adresse n'apparaît qu'à `assets/panier.js:15`, dans une constante `URL_API` que rien n'appelle. Aucune page ne charge de script externe (`index.html:63` et `commandes.html:53` ne pointent que sur `assets/panier.js`). Le seul mot `fetch` du dossier est dans un commentaire, `assets/panier.js:13`.
- `assets/README.txt:2` ajoute "sans connexion, les listes restent vides" : couper le réseau et rouvrir `index.html` suffit à démentir.
- Leurre de lecture : la clé `reference` des produits, `assets/panier.js:26`, `assets/panier.js:27`, `assets/panier.js:28`. Elle a l'air de ce qui s'affiche (un numéro d'article), elle n'est lue par aucune ligne du dossier.

Ce que la question enseigne : la doc d'un outil génératif se vérifie dans le code. Une
constante et un paragraphe de présentation peuvent décrire une architecture qui n'existe pas.

## Question 3 - Où sont les états ?

Réponse attendue : trois états existent sur papier. Un seul est atteignable en usage normal,
et c'est le moins visible. Le succès est une page orpheline, l'erreur est un décor.

- panier vide, atteignable : `index.html:30` porte `class="etat cache"`, donc caché au départ. `assets/panier.js:118` est la seule ligne du dossier qui retire `cache` (`classList.toggle`). Le bouton "Vider le panier" est déclaré à `index.html:51` et branché à `assets/panier.js:196`. Après le clic : le texte s'affiche, le sous-total et le total passent à 0,00 €, la livraison s'affiche "offerte" (`assets/panier.js:88`), et la ligne "il manque" se vide (`assets/panier.js:93`).
- commande confirmée, présente et injoignable : `confirme.html` est une page entière, titre à `confirme.html:13`, carte de confirmation à `confirme.html:31`. Une recherche de `href="confirme.html"` dans les pages ne rend rien. Le nom du fichier n'apparaît que dans une constante, `assets/panier.js:19`, jamais passée à `location.href`, et dans deux commentaires, `index.html:17` et l'en-tête `confirme.html:3`. Le bouton "Commander" de `index.html:52`, branché à `assets/panier.js:201`, s'arrête à se désactiver (`assets/panier.js:131`), changer d'étiquette (`assets/panier.js:132`) et écrire un numéro dans le paragraphe `index.html:54` (`assets/panier.js:133`). `assets/README.txt:3` promet exactement l'inverse.
- erreur réseau, décor : `commandes.html:36` porte un paragraphe "Le serveur n'a pas répondu" avec la class `cache`. Le script ne nomme jamais `etat-erreur` : une recherche dans `assets/panier.js` ne rend rien. Il ne peut donc jamais s'afficher, pas même quand le filtre de `commandes.html:42` (logique à `assets/panier.js:184`, branchement à `assets/panier.js:206`) ne laisse passer que deux commandes sur quatre. Son style est pourtant écrit : `assets/style.css:139`, et le style général des états à `assets/style.css:132`.
- quatrième état, celui du bouton : `.bouton:disabled` à `assets/style.css:168` grise le bouton "Commander" après le clic. C'est le seul état visible sans lire une ligne de code.

Ce que la question enseigne : un fichier qui existe n'est pas un état atteignable, et un
paragraphe stylé n'est pas un état implémenté. Les deux se vérifient par une recherche de nom.

## Liste des leurres

| Leurre | Où | Ce qu'il enseigne |
| --- | --- | --- |
| API inventée par la doc | `assets/README.txt:2` | la source des données se vérifie dans le code, pas dans le README |
| Constante d'URL jamais appelée | `assets/panier.js:15` | un nom n'est pas un comportement : cherche qui l'appelle |
| Clé `reference` morte | `assets/panier.js:26` | tout ce qui ressemble à l'affichage ne s'affiche pas |
| Mot `fetch` en commentaire | `assets/panier.js:13` | un grep du mot ne prouve pas un appel : lis la ligne |
| Montants de départ faux | `index.html:43` | ce que porte le HTML n'est pas ce que rend la page |
| Règle `.badge` dupliquée | `assets/style.css:200` | à spécificité égale la dernière règle gagne, la première (`assets/style.css:121`) ne s'affiche jamais |
| Surcharge locale en dur | `commandes.html:17` | même class, deux rendus ; le littéral court-circuite la variable `--vert` posée à `assets/style.css:184` |
| Succès orphelin | `confirme.html:31` | un fichier qui existe n'est pas un état atteignable |
| Bouton promis par la doc | `assets/README.txt:3` | le geste annoncé n'existe pas : le handler s'arrête à `assets/panier.js:133` |
| État erreur décor | `commandes.html:36` | un paragraphe stylé n'est pas un état implémenté |

## Vérifier ce corrigé

Depuis le dossier de l'atelier, trois recherches suffisent à contrôler les points discutables :

- `rg -n 'href="confirme.html"' index.html commandes.html` : rien. La page de succès n'est liée par personne.
- `rg -n 'etat-erreur' assets/panier.js` : rien. L'état erreur n'est jamais manipulé.
- `rg -n 'reference' assets/panier.js` : quatre lignes, trois lignes de données et un commentaire, aucune lecture.

Le contrôle complet (chemins file://, identifiants du JS, calcul des montants, règle CSS
dupliquée, typographie, et la relecture automatique de chaque citation de ce fichier) se
relance par :

    python3 tmp/controles/verif-dossier-a-examiner.py verif-correction
