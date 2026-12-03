# EX-01 - la clé de l'écran

> Ce fichier est la clé de l'écran `ecran-ex01.html` : ce qui y a été planté, où, et ce que le
> relevé d'un apprenant doit contenir pour être recevable. Il ne se lit pas avant l'atelier, et
> l'atelier ne se note pas. Comme toutes les corrections de ces deux jours, il est public : il ne
> remplace pas un relevé, il le confirme après.

## I. Pourquoi un autre écran que celui du cours

L'écran projeté en ouverture est celui du panier, et le cours en nomme les défauts à voix haute.
Le donner à l'atelier reviendrait à demander de recopier ce qui vient d'être dit. `ecran-ex01.html`
est donc **un autre écran**, de la même entreprise d'étude : réserver son créneau de retrait du
jeudi. Autre page, autres informations, autres défauts. Ce qui se transfère n'est pas l'exemple,
c'est la famille : la même faute peut se commettre sur n'importe quel écran.

## II. Ce qui est planté, famille par famille

Les valeurs de contraste sont mesurées, pas estimées : `selon la formule WCAG 2`, seuil de
linéarisation 0,04045, sans arrondi au seuil.

### A. Hiérarchie et groupement

Le titre de section « Vos créneaux du jeudi » est en **15 px**, la ligne d'agrément (« Votre panier
vous attend, frais et local ! ») en **26 px italique**, et l'étiquette du champ téléphone en
**19 px gras**. Ce qui décide du créneau possible, l'adresse et l'horaire de retrait, est en
**11 px** sous la liste. Trois tailles se disputent le haut de la page et la plus petite porte
l'information la plus utile.

Ligne recevable : « le titre des créneaux est plus petit que la phrase d'agrément et que le nom du
champ : rien ne dit ce qui est le sujet de la page ».

### B. Couleur et contraste

Trois échecs mesurés, tous volontaires :

| Endroit | Mesure | Seuil |
|---|---|---|
| Libellé du bouton « Confirmer mon créneau » (blanc sur `#86c58d`) | **2,02:1** | 4,5:1, texte de 17 px |
| Texte d'un créneau complet (`#a39d97` sur blanc) | **2,68:1** | 4,5:1, texte de 15 px |
| Pied de page (`#9a948e` sur `#fbfaf7`) | **2,87:1** | 4,5:1, texte de 12 px |
| Pastilles d'état (9 px, `#8fd39b` et `#c9c3bd` sur blanc) | **1,76:1** et **1,75:1** | 3:1, objet graphique |

Le bouton est le cas le plus parlant : l'action principale du parcours est le texte le moins lisible
de la page. Les pastilles ajoutent autre chose, et c'est à séparer : « disponible » et « complet » ne
se distinguent **que par la couleur**, donc pas du tout pour qui ne distingue pas le vert du gris.

Ligne recevable : « le libellé du bouton vert est blanc sur vert clair, 2,02:1 : l'action principale
est le texte le moins lisible de la page ».

### C. Rythme des espacements

Les six créneaux sont dans une liste, mais leurs marges droites valent **14, 18, 3, 20, 4 et
12 px** et leurs marges basses **2, 18, 4, 2, 16 et 4 px** : mesuré dans Chromium, il n'y a aucun
rythme. La liste se lit donc en trois paquets de deux, alors qu'elle est une liste de six choix de
même nature.

Ligne recevable : « l'écart entre les créneaux change à chaque ligne : on croit à trois groupes au
lieu d'une liste unique ».

### D. Parcours

Trois choses, une seule ligne suffit :

- **Rien ne dit ce qui se passe après la confirmation.** Pas d'écran suivant, pas de rappel de
  l'adresse, pas de message : le chemin s'arrête au bouton. La page ne promet rien, elle s'arrête.
- **Le retour est invisible.** « modifier mon point de retrait » est un paragraphe de 11 px, sans
  lien, de la couleur d'un texte secondaire : on ne peut pas revenir en arrière, et rien ne dit
  qu'on pourrait.
- **Un créneau complet reste cliquable.** C'est un lien `href="#"` comme les autres : l'interface
  propose un choix qu'elle refuse ensuite.

Ligne recevable : « après le bouton, rien : on ne sait pas si le créneau est réservé, ni ce qu'il
faut faire si on s'est trompé ».

## III. Ce que le capteur en dira, et ce qu'il ne dira pas

Mesuré, le 3 décembre, en passant le capteur d'écran du chapitre 06 sur ce fichier : **cinq constats**.
Les trois contrastes ci-dessus (les deux créneaux complets comptent pour deux constats, une fois chacun),
plus un repère de bonne structure, l'absence de titre de niveau 1. Les huit cibles interactives sont
toutes au-dessus de 24 px : rien de ce côté.

Il ne dira rien non plus des **pastilles** : il mesure les portées de texte, pas les objets graphiques,
donc le seuil de 3:1 d'un indicateur d'état lui échappe. Et il ne dira rien de la hiérarchie, du rythme
ni du parcours, qui ne se mesurent pas à la machine. C'est la leçon de la fin du cours, et cet atelier
la prépare dès la première heure.

## IV. Défauts secondaires, recevables aussi

Un relevé qui trouve l'un de ceux-là à la place d'un défaut de la même famille est recevable :

- le champ téléphone est le seul champ de la page, et il est obligatoire sans que rien ne le dise ;
- l'aide sous le champ promet « nous vous prévenons si un panier manque » alors que la page ne
  demande jamais d'accord pour être prévenu ;
- l'adresse donne une porte, un nombre de marches et un numéro de comptoir, quand le titre de la
  page, lui, ne dit pas où l'on va.

## V. Ce qui n'est pas un défaut

L'italique de la ligne d'agrément, la teinte chaude de cette ligne et la bordure des blocs sont des
choix de goût : ils se discutent, ils ne se mesurent pas. Un relevé qui s'y arrête n'a pas encore
défaut, au sens de l'atelier : il faut un endroit, un effet, et une raison de le corriger.
