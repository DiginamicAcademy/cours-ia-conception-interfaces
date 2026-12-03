[← Chapitre précédent](B-Persona-Panier-Local.md) · [Sommaire](Readme.md)

# C - Ateliers et environnements

> Tout ce que vous avez à faire dans les ateliers de ces deux journées se joue dans un navigateur,
> par un double-clic. Rien à installer, rien à configurer, aucun compte à ouvrir pour mesurer un
> écran. Cette annexe donne les fichiers, ce que chacun fait, et surtout ce qu'il ne fait pas : un
> outil qui ne dit pas sa portée vous rend un verdict que vous n'avez pas à lui laisser rendre.

## Sommaire

- [I. Ouvrir les fichiers](#i-ouvrir-les-fichiers)
- [II. Les trois écrans à confronter](#ii-les-trois-écrans-à-confronter)
- [III. Le capteur d'écran](#iii-le-capteur-décran)
- [IV. Le dossier à examiner](#iv-le-dossier-à-examiner)
- [Points clés](#points-clés)

## I. Ouvrir les fichiers

Les fichiers des ateliers tiennent dans un seul dossier du dépôt, `assets/ateliers/`. Trois voies,
selon ce que le poste permet :

| Voie | Adresse ou geste | Ce qu'elle rend |
|---|---|---|
| Site du cours | `https://diginamicacademy.github.io/cours-ia-conception-interfaces/assets/ateliers/capteur-ecran.html` | La page s'affiche et fonctionne, comme si elle était sur votre disque. C'est la voie la plus courte quand elle répond. |
| Dossier du dépôt | `https://github.com/DiginamicAcademy/cours-ia-conception-interfaces/tree/main/assets/ateliers` | Vous voyez les fichiers. Un fichier HTML affiché par GitHub montre son code, pas son rendu : il faut le télécharger pour l'ouvrir. |
| Copie locale | Téléchargez le ZIP du dépôt (bouton Code, Download ZIP), décompressez, double-cliquez le fichier voulu. | Le rendu complet, hors connexion. C'est la voie qui marche sur un poste sans droit. |

Un fichier d'atelier est **monofichier** : style et script sont dans le fichier, aucune ressource
n'est appelée de l'extérieur. Vous pouvez donc le copier sur une clé, l'envoyer par mail, le rouvrir
chez vous, il se comportera pareil. Le seul dossier multi-fichiers est celui de la section IV : son
objet est justement l'arborescence.

Deux fichiers servent dès la première heure, et ne font pas partie du pack de la section suivante :

- **`ecran-ex01.html`** - l'écran de l'atelier des quatre familles : réserver son créneau de retrait
  du jeudi. C'est volontairement **un autre écran que celui projeté en ouverture**, avec d'autres
  informations et d'autres défauts : vous ne pouvez pas recopier ce qui vient d'être dit, il faut
  regarder. Rien à corriger, rien à régénérer.
- **`correction-ex01.md`** - sa clé, famille par famille, avec les contrastes mesurés et les défauts
  secondaires recevables. Elle se lit après l'atelier, jamais avant.

## II. Les trois écrans à confronter

Trois versions d'un même panier, à ouvrir côte à côte dans trois onglets. Elles ne sont pas là pour
être belles : chacune porte une leçon différente, et la troisième est celle qui dit la vérité.

- **`pack-ecrans/panier-brut.html`** - une première sortie, telle quelle, sans reprise. Ses défauts
  sont délibérés et comptés : contrastes trop faibles mesurables à l'œil, cibles de 18 × 18 et de
  14 × 14 px, champs sans étiquette, un saut de niveau de titre, des clics posés sur des `div`, et
  deux des trois états absents. C'est l'écran à auditer.
- **`pack-ecrans/panier-relance.html`** - le même écran après une relance qui demandait trois
  corrections en une phrase. Trois choses ont bougé, et une a cassé pendant le travail : c'est le
  contre-exemple direct de "une seule chose par relance". Comparez les deux, ne vous fiez pas à
  votre impression, mesurez.
- **`pack-ecrans/panier-relique.html`** - l'état honnête après deux passes. Ce n'est pas une vitrine :
  l'en-tête du fichier liste ce qui n'a pas été traité et pourquoi. Le plus gros mensonge restant est
  un message de confirmation que le code ne peut pas tenir, puisqu'il n'y a aucun serveur derrière.
- **`pack-ecrans/REGISTRE.md`** - la clé : les défauts un par un, l'endroit exact où chacun se trouve,
  la valeur mesurée, et comment vérifier sans aucun outil. Elle est publique, comme toutes les
  corrections de ces deux jours : elle ne remplace pas votre relevé, elle le confirme après.
- **`../html/ecran-panier.html`** - l'écran du panier tel qu'il est montré en salle, plus fourni que les
  trois ci-dessus : il sert de matière quand on veut un écran qui a déjà de la chair.

Les montants sont les mêmes sur les trois écrans : total 20,50 €, 18,45 € avec le code `PANIER10`,
19,47 € avec `VERGER5`. Si un écran vous sort autre chose, vous avez trouvé quelque chose.

## III. Le capteur d'écran

`capteur-ecran.html` est un relevé d'accessibilité qui tourne dans la page, sans réseau. Vous
chargez un fichier HTML (ou vous collez son code, ou vous le glissez), vous cliquez sur Analyser, il
écrit un rapport copiable. Dix contrôles, dont deux mesures franches : le contraste et la taille des
cibles.

- langue déclarée du document, présence d'un `title`, images sans `alt` ;
- **contraste calculé** à la formule WCAG (Web Content Accessibility Guidelines, le référentiel
  d'accessibilité du W3C), fonds composés le long des ancêtres, seuil 4,5:1, et 3:1 pour un texte
  d'au moins 24 px ou 18,66 px en gras ;
- **taille des cibles mesurée** à 24 × 24 px minimum, exception Espacement appliquée ;
- étiquettes des contrôles : un nom accessible trouvé par `label`, `aria-label`, `aria-labelledby`,
  ou le contenu ; un nom trouvé par `title` seul est signalé comme faible ; une étiquette présente mais
  muette de sens ("×", "ici") est signalée à part ;
- sauts de hiérarchie des titres et absence de `h1` ;
- retraits de contour dans les styles embarqués ;
- éléments cliquables à la souris et injoignables au clavier ;
- identifiants dupliqués.

Ce qu'il ne juge pas, et que le rapport rappelle à la fin : l'ordre réel de tabulation, ce que dit un
lecteur d'écran, les états qui ne sont pas à l'écran au moment de l'analyse (menu déplié, modale,
message d'erreur, survol, focus), les feuilles de style externes et les polices web - donc un contraste
porté par une feuille externe lui échappe -, l'information portée par la couleur seule, la pertinence
des `alt`, l'arbre d'accessibilité exposé par le navigateur.

La phrase qui clôt le rapport est la règle de ces deux jours : **ce rapport est un relevé, pas
un verdict : c'est vous qui décidez.** Elle revient à la fin du texte copiable, là où vous la recopiez
dans votre propre relevé. Un voyant vert n'a jamais rendu un écran accessible, et un voyant rouge sur
un composant désactivé n'a jamais rien eu à signaler.

Le bouton « Copier le rapport » peut être refusé par le navigateur: ce n'est pas une panne de
l'atelier. Le relevé reste affiché dans la page, donc sélectionnable à la souris; le recopier à la main
prend dix secondes et rend exactement le même texte.

## IV. Le dossier à examiner

`dossier-a-examiner/` est un petit site de trois pages qui fonctionne, et qui est mal fait
volontairement. Son objet n'est pas de faire tourner un panier mais de vous faire lire une
arborescence : où le code est-il, qu'est-ce qui se répète, d'où viennent les données.

- Ouvrez `index.html` : le panier calcule ses totaux, un bouton le vide, et un message apparaît
  quand il n'y a plus rien dedans. Les deux autres pages s'ouvrent de la même façon. Comme tout le
  reste du pack, le dossier fonctionne sans réseau.
- `LECTURE.md` tient la consigne et les questions. Vingt-cinq minutes, individuel.
- `correction-dossier-a-examiner.md` est le corrigé. Il est posé à l'étage au-dessus du dossier, pas
  dedans : le dossier s'ouvre dans un éditeur, fichier par fichier, et une réponse qu'on trouve en
  listant les matières n'est plus une découverte. Il cite les lignes précises et se lit après votre
  relevé, pas avant.
- `assets/README.txt` est un document de présentation. Il est **faux**, et c'est voulu : la première
  chose que l'on vous demande est de ne pas le croire sur parole.

Ce que ce dossier doit vous apprendre n'est pas écrit ici. La consigne et les questions sont dans
`LECTURE.md`, les réponses dans le corrigé, et l'ordre des deux n'est pas une formalité.

## Points clés

- Les fichiers d'un atelier de ces deux jours s'ouvrent par un double-clic : pas d'installation, pas de
  serveur, et la même page chez vous que dans la salle. Ce que les fichiers ne demandent pas, l'atelier le
  demande parfois : un compte Google pour les générations du chapitre 03 et suivants, et deux commandes de
  Git pour faire partir la spec au dépôt avant la génération.
- Les écrans du pack portent des défauts comptés et une clé de correction publique : mesurer avant de
  juger, puis vérifier avec la clé, dans cet ordre.
- Le capteur passe dix contrôles et mesure deux choses, un contraste et une taille de cible ; il ne
  jugera jamais l'ordre de tabulation, un lecteur d'écran, un état caché ou une feuille externe.
- Un rapport, qu'il soit vert ou rouge, est une matière à décider, pas une décision.
- Le corrigé d'un atelier se lit après son relevé. Avant, il vous dispense de regarder.

---

[← Chapitre précédent](B-Persona-Panier-Local.md) · [Sommaire](Readme.md)
