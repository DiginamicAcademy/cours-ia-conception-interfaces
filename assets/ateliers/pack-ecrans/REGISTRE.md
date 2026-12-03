# Registre du pack "Panier Local" - correction de l'atelier EX-03 (repli hors compte)

Registre **formateur**. Les trois ecrans ne nomment pas leurs defauts : la
decouverte reste faite par les apprenants, par confrontation.

| fichier | ce qu'il represente | corps (`<body>` a `</body>`) |
|---|---|---|
| `panier-brut.html` | la premiere sortie, non cadree | lignes 49 a 114, 64 lignes de contenu |
| `panier-relance.html` | une relance ciblee de trois points, et sa regression | lignes 54 a 120, 65 lignes de contenu |
| `panier-relique.html` | ce qui reste apres deux passes, avec la trace | lignes 79 a 147, 67 lignes de contenu |

Les trois sont monofichiers : CSS dans `<style>`, JS dans `<script>`, logo en
data URI base64, aucun `<link>`, aucun `src` distant, aucun `fetch`, aucune police
web. Double-clic sous Windows, rien a installer, aucun reseau. Le corps de chaque
fichier tient sur un ecran projete (moins de 70 lignes).

Quatrieme fichier du dossier, piece annexe du formateur (pas une piece de
l'atelier) : `calcul-contrastes.py`. Elle recalcule les 25 contrastes, les 10 cotes
de cible et les montants des dix scenarios a partir des valeurs recopiees dans le
script : elle ne lit aucun fichier HTML. Seule la boucle des contrastes compare le
calcul au registre : `python3 calcul-contrastes.py` sort en code 1 quand un contraste
recopie derive. Les cotes et les montants sont imprimes sans comparaison ; si le CSS
ou le JS d'un ecran bouge, c'est a la main qu'il faut recopier les valeurs dans le
script.

## Comment les chiffres de ce registre ont ete produits

- **Contrastes** : formule des luminances relatives WCAG 2.x recalculee
  (`L = 0,2126 R + 0,7152 G + 0,0722 B` ; canal lineaire `((c+0,055)/1,055)^2,4`
  au-dela de 0,04045 ; rapport `(Lclair+0,05)/(Lsombre+0,05)`). Aucune valeur
  estimee : chaque couple de couleurs est dans la calculette, qui le recalcule.
- **Tailles de cible** : cotes ecrites dans le CSS. Les trois fichiers posent
  `*{box-sizing:border-box}` en premiere ligne de style, donc **la cote declaree
  est la cote rendue** : pas de surprise de modele de boite entre les navigateurs.
  Mesure a 100 % de zoom, echelle Windows a 100 % (les px CSS dependent des deux).
- **Montants** : les deux ecritures JavaScript du pack sont emulees scenario par
  scenario (flottants dans `brut` et `relance`, centimes entiers dans `relique`),
  arrondi de `Math.round` inclus. Python arrondit au pair, JS arrondit a 0,5
  au-dessus : la calculette reproduit celui de JS, pas celui de Python.
- **Aucun navigateur n'a ete utilise** a la fabrication de ce pack. Tout ce qui
  suit comme "valeur attendue" est attendu sur l'ecran et se confirme avec les
  methodes ci-dessous.

Seuils appliques, verifies le 03/12/2026 sur les pages "Understanding" du W3C :

- **SC 1.4.3 Contraste minimal (AA)** : 4,5:1 en texte normal, 3:1 en grand texte.
  Grand = 18 pt (24 px) ou 14 pt en gras (18,66 px). Tous les textes
  mesures ici font 11 a 15 px : **le seuil qui s'applique est 4,5:1 partout**.
  Le W3C precise qu'au seuil on n'arrondit pas (4,499:1 echoue).
- **SC 2.5.8 Taille minimale de cible (AA)** : 24 x 24 px CSS, avec une exception
  *Espacement* (deux cibles trop petites dont les cercles de 24 px ne se
  chevauchent pas peuvent s'en prevaloir).
- **SC 2.5.5 Taille de cible renforcee (AAA)** : 44 x 44 px CSS.
- **Exception 1.4.3** reprise plus bas : le texte d'un composant d'interface
  inactif n'a aucune exigence de contraste.

## Comment verifier a la main, sans rien installer

Chrome ou Edge (les deux sont des navigateurs installs d'office ou gratuits) ; a
defaut Firefox, dont le panneau Accessibilite mesure aussi le contraste.

1. **Contraste** : Inspecter, selectionner le texte, panneau Styles, cliquer le
   rectangle de couleur en regard de `color` : le selecteur affiche le rapport et
   les badges AA et AAA. Attendu, a l'arrondi pres de l'outil : 3,19 ; 3,14 ;
   3,32 ; 3,45 pour `brut`, et 1,80 pour le bouton de `relance`. Hors outil :
   recopier les deux couleurs dans `calcul-contrastes.py` et relancer.
2. **Cote de cible** : dans la console, `document.querySelector(".q").getBoundingClientRect()`
   renvoie `{width: 18, height: 18}` sur `brut`, `{width: 44, height: 44}` sur
   `relance` et `relique`. Le modele de boite du panneau Elements affiche la meme
   cote. Pour le lien de suppression : remplacer `.q` par `.x`.
3. **Etiquettes et roles** : dans la console,
   `document.getElementById("promo").labels.length` vaut `0` dans `brut`, `1` dans
   `relance` et `relique` ; `document.querySelector(".qty").labels.length` vaut `0`
   dans les trois ; `document.querySelector(".btn-valider").tagName` vaut `DIV`
   dans `brut`, `BUTTON` dans les deux autres.
4. **Focus clavier** : Tab depuis la barre d'adresse. Dans `brut`, "Appliquer"
   et "Valider la commande" ne sont jamais atteints (ce sont des `div`) ; dans
   `relique`, un anneau bleu entoure chaque element atteint.
5. **Etats** : gestes et resultats attendus au paragraphe "Verite terrain".

---

## panier-brut.html - 17 defauts, cinq familles

Familles : structure et etiquettes (7), contraste mesurable (4), taille de cible
AA (1), visee et niveau AAA (1), etats absents (4).

| n | defaut | ligne | valeur attendue | verifier |
|---|---|---|---|---|
| B1 | "Valider la commande" est une `<div onclick>`, pas un bouton : pas de role, pas de focus, inaccessible au clavier | CSS 44, HTML 65 | `tagName` = `DIV` ; jamais atteint au Tab | methodes 3 et 4 |
| B2 | meme faute pour "Appliquer" (2e occurrence de la famille) | CSS 43, HTML 63 | `DIV`, jamais atteint au Tab | methodes 3 et 4 |
| B3 | champ code promo sans `<label>` : le `placeholder` tient lieu d'etiquette et disparait a la premiere saisie | HTML 62 | `labels.length` = `0` | methode 3 |
| B4 | trois champs quantite `<input type="text">` sans etiquette ni `aria-label` (l'en-tete de colonne ne les nomme pas a un lecteur d'ecran) | HTML 57, 58, 59 | `labels.length` = `0` sur les trois | methode 3 |
| B5 | une action (retirer une ligne) est rendue par un lien `href="#"` : il mene a l'ancre vide, pas a une page | HTML 57, 58, 59 | `href` = `#`, l'adresse gagne un `#` au clic | Inspecter, ou clic puis adresse |
| B6 | saut de niveau de titre : `h1` puis `h3`, aucun `h2` | HTML 54 | hierarchie `h1 > h3` | panneau Accessibilite, ou Inspecter |
| B7 | `<img>` du logo sans attribut `alt` : image porteuse de sens sans texte de remplacement | HTML 51 | attribut `alt` absent | Inspecter l'element |
| B8 | prix unitaire trop clair | CSS 36 (lignes 57 a 59) | **3,19:1** (`#909090` sur `#ffffff`, 14 px) contre 4,5:1 | methode 1 |
| B9 | mention des codes promo trop claire | CSS 41 (HTML 61) | **3,14:1** (`#8c8c8c` sur `#f7f7f7`, 13 px) | methode 1 |
| B10 | lien "Continuer mes achats" trop clair | CSS 45 (HTML 66) | **3,32:1** (`#8d8d8d` sur `#ffffff`, 14 px) | methode 1 |
| B11 | lien "x" de suppression trop clair | CSS 40 (lignes 57 a 59) | **3,45:1** (`#8a8a8a` sur `#ffffff`, 13 px) | methode 1 |
| B12 | cibles "-" et "+" de 18 x 18 px, six cibles concernees | CSS 38 (lignes 57 a 59) | **18 x 18 px** contre 24 minimum (SC 2.5.8). L'exception Espacement ne sauve pas : le cercle de 24 px centre sur un bouton chevauche le champ quantite adjacent, qui est une cible | methode 2 |
| B13 | cible "x" de 14 x 14 px, glyphe a 13 px | CSS 40 | **14 x 14 px** contre 24, mais l'exception Espacement de 2.5.8 s'applique : le cercle de 24 px centre sur elle ne touche aucune autre cible (les trois "x" sont espaces d'environ 38 px entre centroide, et le bouton le plus proche est de l'autre cote de la colonne Sous-total) ; ni ce capteur ni aucun verificateur automatique ne la signalera en taille AA. Ce qui reste : l'echec aux 44 x 44 de SC 2.5.5 (niveau AAA, non exige) et le glyphe de 13 px, difficile a viser : defaut de visee, arbitrage de forme, pas un echec de taille AA | methode 2 |
| B14 | etat "panier vide" inexistant : apres retrait des trois lignes, il reste "Total : 0,00 €", le bouton actif, aucun message | HTML 64 ; JS `maj` 77, `retirer` 97 | 0 ligne, 0,00 €, bouton cliquable | geste : les trois "x", lire l'ecran |
| B15 | etat "succes" inexistant : "Valider" n'ecrit que dans la console | JS 109 et 110 | rien ne change a l'ecran ; `commande transmise` dans la console | geste : Valider, puis F12, Console |
| B16 | etat "erreur de saisie" inexistant : aucune garde sur la quantite | JS 82 et 95 (`parseInt`) | quantite `abc` => sous-total et total en **NaN €** | geste : remplacer 2 par abc, tabuler |
| B17 | le champ code promo ne repond jamais : code valide ou inconnu, seul le total bouge (ou rien) | JS `appliquer` 103 a 107 | `BONJOUR` => aucun message, total inchange | geste : BONJOUR puis Appliquer |

**Temoins sains du meme fichier**, pour que le defaut soit isolable et jugable :
corps `#3a3a3a` sur blanc, 11,37:1 ; en-tetes de colonne `#6f6f6f`, 5,02:1 ;
bouton "Valider" `#333333` sur `#eeeeee`, **10,89:1** (chiffre a retenir, il sert
de reference a la regression de la piece 2) ; glyphes "-" et "+" `#3a3a3a` sur
`#f0f0f0`, 9,98:1.

Deux points qu'un outil signalerait et que ce registre ne score pas : le gris du
`placeholder` est choisi par le navigateur, pas par nous (B3 est compte comme
defaut d'etiquette, pas comme defaut de contraste) ; et l'absence de `<caption>`
n'est pas une exigence normative pour un tableau de donnees simple.

## panier-relance.html - trois corrections, une regression

La relance adressee est recopiee en tete du fichier : une seule adresse, trois
demandes. Les trois sont parties. Une quatrieme chose est partie aussi.

**Corrige, exactement trois points**

| n | correction | ligne | valeur attendue | verifier |
|---|---|---|---|---|
| C1 | etiquette du champ code promo (B3 leve) | HTML 67 | `<label for="promo">` present, `labels.length` = `1` | methode 3 |
| C2 | cibles "-" et "+" portees a 44 x 44 (B12 leve) | CSS 42 | **44 x 44 px**, au niveau AAA (SC 2.5.5) | methode 2 |
| C3 | la `<div>` "Valider" est devenue un `<button type="button">` (B1 leve) | HTML 71 | `tagName` = `BUTTON`, atteint au Tab | methodes 3 et 4 |

**La regression introduite**

| n | regression | ligne | valeur attendue | verifier |
|---|---|---|---|---|
| R1 | en creant le bouton, la sortie l'a aussi repeint : texte blanc sur vert `#a8cf45`. Le bouton passait de **10,89:1** dans `brut` a **1,80:1** ici. Le seul element sur lequel l'apprenant doit cliquer pour commander est devenu le moins lisible de l'ecran | CSS 49 | **1,80:1** (`#ffffff` sur `#a8cf45`, 15 px gras) contre 4,5:1. Le libellé est intact, le role est bon, la cote est bonne : c'est bien le contraste qui a casse | methode 1, en comparant avec `brut` CSS 44 |

Un seul point casse, volontairement. Deux lectures a faire en salle, toutes deux
utiles : la relance portait trois choses en une fois, donc aucun moyen d'attribuer
la regression a l'une d'elles (c'est le prix de "une adresse, trois demandes", et
le contre-exemple direct de la consigne "une seule chose par relance") ; et la
sortie est valide au sens strict (HTML conforme, bouton reel, etiquette reelle,
cotes correctes). Une sortie valide n'est pas un ecran corrige.

**Ce qui subsiste dans `relance`** (rien n'avait ete demande la-dessus) : B2, "Appliquer"
est toujours une `div` (HTML 69 - la relance nommait "Valider", la sortie n'a converti
que celui-la) ; B4, les trois champs quantite sont toujours `type="text"` sans etiquette
(HTML 62 a 64 - l'etiquette est alle au seul champ promo) ; B5 ; B6, `h3` toujours sans
`h2` (HTML 59) ; B7, `img` toujours sans `alt` (HTML 56) ; B8 a B11 a l'identique
(3,19 ; 3,14 ; 3,32 ; 3,45 - CSS 40, 45, 50 et 44) ; B13, le "x" toujours a 14 x 14
(CSS 44) ; et les quatre etats toujours absents (B14 a B17 : `console.log` ligne 116,
les deux `parseInt` dans `maj()` et `q()`).

## panier-relique.html - l'etat honnete apres deux passes

**Traite pendant les deux passes** (ancres verifiees) : les quatre gris remontent
au-dessus du seuil - prix unitaire `#6b6b6b`, 5,33:1 (CSS 59) ; mention promo
`#5f5f5f` sur `#f2f4f2`, 5,78:1 (CSS 64) ; lien "Continuer mes achats" `#1a56b0`,
7,00:1 (CSS 70) ; lien "x" `#5f5f5f`, 6,39:1 (CSS 63). Bouton "Valider" blanc
sur `#1e7a3c`, **5,38:1** (CSS 68, R1 reparee). Logo dote d'un `alt` (HTML 81).
Titre `h2` (HTML 84). Quantites en `type="number" min="1" step="1"` (HTML 87 a 89,
B16 neutralisee). Cible "x" portee a 24 x 24 (CSS 63). Champ quantite a 48 x 44
(CSS 62). Etat "panier vide" (HTML 91). Zone de message d'etat (HTML 99, CSS 73 a
75). Anneau de focus visible (CSS 76).

**Ce que l'ecran affiche** : total `20,50 €` ; avec `PANIER10`, `18,45 €` ; avec
`VERGER5`, `19,47 €` ; bouton "Valider" gris et inactif quand le panier est vide
(CSS 69) ; message rouge si le code est inconnu ou si une quantite est invalide ;
message vert "Commande transmise aux producteurs" quand on valide.

**Ce qui n'est pas traite, et pourquoi** (cette liste recoupe les neuf points du
commentaire HTML en tete de fichier : le registre y ajoute "Appliquer" div, que le
fichier ne consigne pas ; le fichier y ajoute "rien n'a ete instrumente", qui n'est
pas ici ; le dernier point - etiquettes des champs quantite - ne figure encore
nulle part) : etat de chargement, parce qu'aucun appel reseau
n'est attendre et que le simuler avec un minuteur mentirait sur ce que l'on
regarde ; erreur de transmission, parce qu'il n'y a pas de back-office dans un
monofichier - le message de succes est une promesse que le code ne tient pas,
c'est le plus gros mensonge restant ; prix et quantites en dur dans le script
(ligne 103), sans source de verite ; codes promo en dur (ligne 107), la regle de
gestion appartient au commercial ; "Continuer mes achats" toujours `href="#"`
(HTML 98), l'adresse du catalogue n'est pas dans le perimetre de l'atelier ;
"Appliquer" toujours une `<div>` (HTML 95) ; zone de message sans `aria-live`
(HTML 99) : le retour visuel n'est pas annonce a un lecteur d'ecran ; cible "x"
a 24 x 24, pas aux 44 x 44 du niveau AAA - les tenir decomposerait la hauteur de
ligne, c'est un arbitrage de forme, donc un arbitrage formateur ; montants sans
separateur de milliers, au-dela de 1000 euros l'affichage devient `1234,56 €` ;
etiquettes des trois champs quantite toujours absentes (HTML 87 a 89) : le passage
a `type="number"` a corrige la saisie, pas le nom du champ - ni `<label>` ni
`aria-label` ne les nomme, et le capteur du pack les signale trois fois.

**Point a signaler au correcteur** : le bouton "Valider" desactive (CSS 69) rend
`#9aa39c` sur `#e8efe9`, soit **2,22:1**. Ce capteur ne le verra pas : il mesure
l'etat affiche et ne joue pas les scripts. A l'ouverture, le bouton est actif -
blanc sur `#1e7a3c`, 5,38:1 ; l'etat desactive n'apparait qu'apres avoir vide le
panier, geste que le capteur ne fait pas. Et meme vu, ce ne serait pas un defaut :
SC 1.4.3 n'exige rien pour un composant d'interface inactif, et le controle de
contraste du capteur ecarte explicitement les portees `disabled`,
`fieldset[disabled]` ou `aria-disabled`.

**Ce que le capteur signale en plus, et ce qu'on en fait** : les six boutons de
quantite ("-" et "+") de chaque ecran tombent en "etiquette non descriptive" - le
nom existe, il ne dit pas ce que la cible fait hors contexte. Compte mesure le
03/12/2026 sur les trois fichiers : neuf constats de ce type sur `brut` (six
boutons et trois liens "x"), neuf sur `relance`, six sur `relique`, plus quatre
"aucune etiquette accessible" sur `brut` (les trois champs quantite et le champ
code promo) et trois sur `relance` comme sur `relique`. Le capteur a raison de le
signaler et il aurait tort de le trancher : a l'oeil, le geste est evident, le
champ est encadre par ses deux boutons ; au lecteur d'ecran, la cible s'annonce
"moins" ou "plus" sans rien d'autre. La ligne de releve qui va bien dit les deux,
et la correction tient en un `aria-label`.

## Verite terrain des montants et des etats

Deux ecritures cohabitent dans le pack : flottants (`brut`, `relance`), centimes
entiers (`relique`). Elles concordent sur les dix scenarios testes. La seconde
n'est donc pas une correction, c'est un garde-fou.

| scenario | total affiche (les deux ecritures) |
|---|---|
| initial, quantites 2, 1, 1 | 20,50 € |
| avec `PANIER10` (-10 %) | 18,45 € (remise 2,05 €) |
| avec `VERGER5` (-5 %) | 19,47 € (remise 1,03 €) |
| "-" sur la ligne 1 (1, 1, 1) | 17,10 € |
| "-" sur la ligne 1 avec `PANIER10` | 15,39 € |
| ligne 1 portee a 3 (3, 1, 1) | 23,90 € |
| ligne 1 portee a 3 avec `VERGER5` | 22,70 € |
| ligne 1 retiree (x, 1, 1) | 13,70 € |
| ligne 1 retiree avec `PANIER10` | 12,33 € |
| panier vide (x, x, x) | 0,00 € |

Sous-totaux d'une ligne, quantites de 0 a 3 : ligne 1, de 0,00 a 10,20 € ; ligne 2,
de 0,00 a 12,60 € ; ligne 3, de 0,00 a 28,50 €. Quantites 2, 0, 1 dans `brut` :
16,30 €.

**Deux scenarios se jouent de tres pres** : avec `VERGER5`, la valeur flottante
vaut 19,474999999999998 (pour 19,475 exact) et 22,704999999999998 (pour 22,705).
L'affichage descend d'un cheveu dans les trois fichiers, ce qui donne le bon
resultat (remises de 1,03 € et 1,20 € en arrondi commercial), mais la marge est de
l'ordre de 1e-13. Si le code des montants change, ces deux lignes sont
à revérifier ; la calculette les signale.

Gestes et resultats attendus (memo pour la phase "confrontation") :

| geste | `brut` | `relance` | `relique` |
|---|---|---|---|
| quantite remplacee par `abc` puis Tab | total "NaN €" | idem | quantite ramenee a 1, message rouge "Quantité de la ligne 1 corrigée : minimum 1." |
| quantite portee a 0 | sous-total 0,00 €, aucun message | idem | corrigee a 1 avec message rouge |
| "-" sur une ligne a 1 | passe a 0, le total baisse | idem | reste a 1 |
| les trois "x" cliques | "Total : 0,00 €", Valider actif, rien d'autre | idem | "Votre panier est vide...", message rouge, Valider gris et inactif |
| `PANIER10` puis Appliquer | total 18,45 €, **aucun message** | idem | total 18,45 € et message vert "Code PANIER10 appliqué : -10 %." |
| `BONJOUR` puis Appliquer | total inchange, **aucun message** | idem | message rouge "Code BONJOUR inutilisable : le total reste plein tarif." |
| Valider | rien a l'ecran, `commande transmise` en console | idem | message vert, Valider gris et inactif |

## Ce que je n'ai pas pu prouver, et confiance par element

- **Aucun rendu dans un navigateur** : le pack est ecrit et relu, pas affiche. Les
  contrastes sont le produit de la formule, pas une lecture d'outil ; un selecteur
  affichera 3,2 au lieu de 3,19 selon son arrondi. Confiance 5/5 sur le calcul,
  4/5 sur ce que l'outil affichera.
- **Cotes de cible** : `box-sizing:border-box` etant pose, la cote declaree est la
  cote rendue a 100 % de zoom et echelle 100 %. Confiance 5/5 sur la cote, 4/5 sur
  ce que verra un poste dont l'echelle Windows est a 125 ou 150 %.
- **Fleches de `input type="number"`** (les deux triangles de `relique`) : taille
  fixee par le navigateur, donc exception "controle du navigateur" de SC 2.5.8.
  Non verifie, non score.
- **Niveaux A et AA** rappeles pour les criteres hors mesure (1.1.1 texte
  alternatif, 1.3.1 information et relations, 2.1.1 clavier, 3.3.2 etiquettes ou
  instructions, 4.1.2 nom role valeur) : tenus de manuel, pas revérifiés ce jour.
  Les trois seuils chiffres utilises en salle (4,5:1 ; 24 px ; 44 px) l'ont ete a
  la source.
- **Les libelles de message** de `relique` sont ceux ecrits dans le code, pas ceux
  d'un rendu.

Sources : pages "Understanding SC 1.4.3" et "Understanding SC 2.5.8" (W3C,
WCAG 2.2), consultees le 03/12/2026 pour les seuils, l'exception Espacement et
l'exception des composants inactifs. Sujet, persona et ateliers : cours
"Concevoir des interfaces avec l'IA", chapitres 02 a 06 et EX-03 ; *Panier
Local*, fiche persona (Youssef, comptoir de retrait).

## Usage en salle si les comptes de l'outil manquent toujours

Ouvrir les trois fichiers cote a cote. **Confrontation** d'EX-03 sur
`panier-brut.html` : une ligne par chose, un verdict par ligne, mesures a l'appui
(17 defauts plants, dont la cible "x" en visee et niveau AAA, pas en taille AA ;
les 8 attends de la fiche suffisent a l'exercice). **Relance** :
comparer `brut` et `relance`, trouver R1, dire ce que la relance a casse et ce
qu'elle n'a pas effleure. **Trace** : `panier-relique` montre qu'on clot sur une
liste de ce qui reste, pas sur une impression de propre. La ligne "reste a
redemander" de la fiche se remplit avec les dix points de la derniere section.
