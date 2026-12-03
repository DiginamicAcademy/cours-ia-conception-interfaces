# Correction - Lire une arborescence générée par un outil d'IA

À lire après votre relevé, pas avant.
Les chemins sont donnés relativement au dossier de matière `dossier-a-examiner/`.
Chaque citation est `chemin/fichier:ligne`. Les numéros ont été contrôlés par un script, le
contenu des lignes est relu à la main.

## Question 1 - Quels composants se répètent ?

Réponse attendue : quatre composants reviennent sur les trois pages sans aucun mécanisme de
partage (ni gabarit, ni include, ni composant) : le bandeau, le pied de page, la carte
`.carte-produit`, le badge. Ils ne sont pas recopiés à l'identique partout : deux écarts
comptent, et ils portent le même nom de class. Celui qui change d'apparence sans changer de
nom est `.carte-produit`.

- bandeau : `index.html:18`, `commandes.html:24`, `confirme.html:19` -> même `<header class="bandeau">`, même `<p class="logo">`, même `<nav class="nav-principale">`. Sur les deux pages du parcours liées, seul le lien qui porte `lien-actif` se déplace (`index.html:21`, `commandes.html:28`). Sur `confirme.html`, aucun des deux liens de la navigation n'a ce rôle (`confirme.html:22`, `confirme.html:23`) : le bandeau est recopié, le lien actif a disparu d'ici.
- pied de page : `index.html:59`, `commandes.html:49`, `confirme.html:43` -> même `<footer class="pied">`, même phrase.
- carte : `index.html:33`, `index.html:38`, `commandes.html:38`, `confirme.html:31` -> la class `carte-produit` sert quatre fois sur trois pages. A `confirme.html:31`, elle est doublée d'une class de plus (`succes`), qui change la bordure gauche (`assets/style.css:183`).
- badge : `index.html:40` et `confirme.html:34` l'écrivent en HTML, `assets/panier.js:150` le construit pour les commandes. Le composant est donc partagé par les deux bouts du dossier, le HTML et le JS.
- la divergence : la feuille commune pose `border-left: 4px solid var(--bleu)` à `assets/style.css:67`. `commandes.html:17` redonne la même class avec `border-left: 4px solid #67b26f`, dans un bloc `<style>` ouvert à `commandes.html:14`, donc après le `<link>` de `commandes.html:13`. À spécificité égale le dernier venu gagne : barre bleue sur le panier, barre verte sur les commandes, pour une class identique.
- deux mécanismes, un même liseré vert. Le vert de `commandes.html:17` est écrit en dur (`#67b26f`) dans le `<style>` de la page. Le vert de la carte de `confirme.html:31` passe par une variable : `border-left-color: var(--vert)` à `assets/style.css:184`, la variable étant posée à `assets/style.css:11`. Même rendu à l'œil, deux sources différentes : changer `--vert` ne bouge que `confirme.html`, pas `commandes.html`. Les deux observations sont exactes et se valent.
- rien dans les noms, rien dans les commentaires n'annonce la surcharge : le commentaire du bloc `<style>`, `commandes.html:15`, dit même le contraire de ce que fait le bloc. Les seuls indices sont la ligne `commandes.html:17` elle-même et la class `succes` de `confirme.html:31`.

Ce que la question enseigne : une class n'est pas un composant. Deux pages peuvent porter le
même nom et deux rendus différents, sans que personne n'informe de l'écart.

## Question 2 - D'où viennent les données ?

Réponse attendue : de deux tableaux écrits en dur dans `assets/panier.js`. Aucun appel réseau
dans le code. La documentation est fausse sur ce point.

- `assets/panier.js:25` ouvre `const PRODUITS = [` : les trois articles du panier, prix et quantités inclus.
- `assets/panier.js:32` ouvre `const COMMANDES = [` : les quatre commandes de l'historique, date, montant, statut.
- `assets/panier.js:80` est l'origine unique des montants : `sousTotal += article.prix * article.quantite;`.
- `assets/panier.js:83` décide la livraison : nulle si le panier est vide ou si le seuil est atteint, sinon le tarif. Le seuil est écrit à `assets/panier.js:40` (`SEUIL_LIVRAISON_OFFERTE = 80`), le tarif à `assets/panier.js:41` (`PRIX_LIVRAISON = 4.90`). Seul `4.90` est écrit en dur dans le dossier ; la forme "4,90 €" n'y existe comme texte nulle part, elle est produite par la fonction de formatage, `assets/panier.js:47` (`toFixed(2)`, puis remplacement du point par la virgule, puis ajout du symbole).
- Valeurs réellement à l'écran, produites par ces lignes : sous-total 63,10 €, livraison 4,90 €, total 68,00 €, et la phrase "Il manque 16,90 € pour la livraison offerte." qui s'écrit dans le paragraphe de `index.html:49`.
- Preuve du faux : `assets/README.txt:2` affirme que les données viennent de l'API `/v1/produits`. Cette adresse n'apparaît qu'à `assets/panier.js:15`, dans une constante `URL_API` que rien n'appelle. Aucune page ne charge de script externe (`index.html:63` et `commandes.html:53` ne pointent que sur `assets/panier.js`). Le seul mot `fetch` du code est dans un commentaire, `assets/panier.js:13`.
- `assets/README.txt:2` ajoute "sans connexion, les listes restent vides". Cela se dément sans avoir à couper le réseau, ce que la salle ne permet pas : aucune ligne de code n'appelle `fetch`, `XMLHttpRequest` n'apparaît nulle part, aucun `<script src>` ne sort du dossier. Dans Chrome, F12, onglet Réseau, puis rechargement de `index.html` : aucune requête ne part et les listes restent affichées.
- Leurre de lecture : la clé `reference` des produits, `assets/panier.js:26`, `assets/panier.js:27`, `assets/panier.js:28`. Elle a l'air de ce qui s'affiche (un numéro d'article), elle n'est lue par aucune ligne du dossier.

Ce que la question enseigne : la doc d'un outil génératif se vérifie dans le code. Une
constante et un paragraphe de présentation peuvent décrire une architecture qui n'existe pas.

## Question 3 - Où sont les états ?

Réponse attendue : deux réponses distinctes, que la feuille d'énoncé sépare en 3a et 3b.
3a, l'état erreur ne peut jamais s'afficher. 3b, `confirme.html` n'est relié par aucune page.
Des trois états écrits sur papier, un seul est atteignable en usage normal, et c'est le moins
visible.

- panier vide, atteignable : `index.html:30` porte `class="etat cache"`, donc caché au départ. `assets/panier.js:118` est la seule ligne du dossier qui retire `cache` (`classList.toggle`). Le bouton "Vider le panier" est déclaré à `index.html:51` et branché à `assets/panier.js:196`. Après le clic : le texte s'affiche, le sous-total et le total passent à 0,00 €, la livraison s'affiche "offerte" (`assets/panier.js:88`), et la ligne "il manque" se vide (`assets/panier.js:93`).
- 3a, erreur réseau, décor : `commandes.html:36` porte un paragraphe "Le serveur n'a pas répondu" avec la class `cache`. Le script ne nomme jamais `etat-erreur` : une recherche dans `assets/panier.js` ne rend rien. Il ne peut donc jamais s'afficher, pas même quand le filtre de `commandes.html:42` (logique à `assets/panier.js:184`, branchement à `assets/panier.js:206`) ne laisse passer que deux commandes sur quatre. Son style est pourtant écrit : `assets/style.css:139`, et le style général des états à `assets/style.css:132`.
- 3b, commande confirmée, page orpheline : `confirme.html` est une page entière, titre à `confirme.html:13`, carte de confirmation à `confirme.html:31`. Une recherche de `href="confirme.html"` dans les pages ne rend rien. Le nom du fichier n'apparaît qu'en commentaire ou en chaîne, jamais dans un `href` ni dans un `location.href`. Quatre endroits le nomment : `assets/panier.js:19` (valeur d'une constante), `confirme.html:3` (en-tête du fichier), `assets/style.css:148` (commentaire de la section boutons), `LECTURE.md:7` (la consigne d'ouverture de l'énoncé) ; `assets/style.css:4` le mentionne sans l'extension. Le bouton "Commander" de `index.html:52`, branché à `assets/panier.js:201`, s'arrête à se désactiver (`assets/panier.js:131`), changer d'étiquette (`assets/panier.js:132`) et écrire un numéro dans le paragraphe `index.html:54` (`assets/panier.js:133`). `assets/README.txt:3` promet exactement l'inverse.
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
| Commentaire faux sur la carte | `commandes.html:15` | "même style que la feuille commune" : le bloc change la bordure gauche |
| Commentaire faux sur le badge | `assets/style.css:193` | "variante compacte pour les listes denses" : ce bloc s'applique à toutes les étiquettes |
| Montants de départ faux | `index.html:43` | ce que porte le HTML n'est pas ce que rend la page |
| Règle `.badge` dupliquée | `assets/style.css:200` | à spécificité égale la dernière règle gagne, la première (`assets/style.css:121`) ne s'affiche jamais |
| Surcharge locale en dur | `commandes.html:17` | même class, deux rendus ; le littéral `#67b26f` court-circuite `--vert`, posée à `assets/style.css:11`, employée à `assets/style.css:184` |
| Succès orphelin | `confirme.html:31` | un fichier qui existe n'est pas un état atteignable |
| Bouton promis par la doc | `assets/README.txt:3` | le geste annoncé n'existe pas : le handler s'arrête à `assets/panier.js:133` |
| État erreur décor | `commandes.html:36` | un paragraphe stylé n'est pas un état implémenté |

## Vérifier ce corrigé

Depuis le dossier de matière `dossier-a-examiner/`, trois recherches suffisent à contrôler
les points discutables :

- `rg -n 'href="confirme.html"' index.html commandes.html` : rien. La page de succès n'est liée par personne.
- `rg -n 'etat-erreur' assets/panier.js` : rien. L'état erreur n'est jamais manipulé.
- `rg -n 'reference' assets/panier.js` : cinq lignes, trois lignes de données et deux lignes de commentaire, aucune lecture.

Le contrôle complet (chemins file://, identifiants du JS, calcul des montants, règle CSS
dupliquée, typographie) est porté par un script de relecture hors dépôt. Les citations de ce
fichier se contrôlent à la main, ligne par ligne, avec les trois recherches ci-dessus.
