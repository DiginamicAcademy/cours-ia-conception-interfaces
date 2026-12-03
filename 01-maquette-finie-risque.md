[Sommaire](Readme.md) · [Chapitre suivant →](02-ecrire-spec-ecran.md)

# 01 - Une maquette finie est un risque

> Personne ne jette une maquette bien présentée. C'est tout le problème : plus un écran a l'air fini,
> moins on ose le discuter, et plus les choix qui ne viennent pas de vous ont de chances de survivre
> jusqu'en production. Avant de demander quoi que ce soit à une machine, apprenez à
> **séparer ce que vous aviez dit de ce qu'elle a rempli à votre place.**

## Objectifs

À l'issue de ce chapitre, vous serez capable de :

- **Repérer** ce qu'un modèle a rempli à votre place sur un écran que vous n'aviez pas complètement décrit.
- **Distinguer** la finition de la justesse : un écran peut être très beau et entièrement faux.
- **Évaluer** ce que répond chaque niveau de fidélité, et ce que coûte l'abandon d'un écran léché.
- **Classer** les défauts d'une interface en quatre familles, avec des mots que deux personnes peuvent s'échanger.
- **Anticiper** les quatre choses qu'une interface générée a le plus de mal à produire d'elle-même.

## Sommaire

- [I. Un écran, un vote](#i-un-écran-un-vote)
- [II. Ce qu'un modèle remplit en silence](#ii-ce-quun-modèle-remplit-en-silence)
- [III. La fidélité est un niveau de question](#iii-la-fidélité-est-un-niveau-de-question)
- [IV. Quatre classes de défaut que la finition n'efface pas](#iv-quatre-classes-de-défaut-que-la-finition-nefface-pas)
- [V. Ce qu'une interface générée rate par construction](#v-ce-quune-interface-générée-rate-par-construction)
- [VI. Ce que le métier a déjà nommé](#vi-ce-que-le-métier-a-déjà-nommé)

## I. Un écran, un vote

**Accroche (sondage) :** pas de plan annoncé, pas de présentation de logiciel. Un écran est projeté, et c'est tout.

> 🎯 **Le vote.** Une question, une consigne : « **Livrable, ou pas livrable ?** » On lève la main.
> Le nombre est écrit au tableau, et il n'y sera plus touché.

![Écran de panier de Panier Local projeté en ouverture du cours : quatre lignes de produit avec photo, prix, badge « En stock », note en étoiles et producteur souligné comme un lien, un sélecteur de quantité, et à droite un récapitulatif avec un total en gris pâle et deux boutons côte à côte](assets/ecran-panier-vote.svg)

**Le déroulé, dans l'ordre.**

1. **L'écran arrive sans explication.** Un écran de panier de *Panier Local*, la plateforme de commande auprès de producteurs locaux sur laquelle ces deux jours travaillent : photos, noms, quantités, un total, deux boutons, des avis, un pied de page. Rien ne le signale comme provisoire — il a la densité et la tenue d'un écran qu'on mettrait en ligne.
2. **La salle vote**, une main levée par personne, sans discussion d'abord.
3. **Le résultat est écrit au tableau** : un nombre, pas un palmarès. Personne n'est renvoyé à une erreur, le but n'est pas de se tromper mais de savoir sur quoi l'on a de l'assurance.
4. **Le formateur révèle alors, point par point**, en montrant à chaque fois l'endroit précis de l'écran :
   - **la moitié de ce que vous lisez n'existe pas** : les prix viennent du catalogue que vous avez en main, et c'est précisément ce qui rend l'écran crédible ; le stock, la note, le nombre d'avis, la ville du producteur et son année de création n'y figurent pas ; personne ne les a relus, parce que personne ne les a écrits ;
   - **le catalogue de la fiche ne contient aucune quantité** : ce panier en a pourtant, donc un total, et rien à l'écran ne distingue les nombres qui viennent de la base de ceux qui ont été ajoutés pour remplir le cadre ;
   - **les deux boutons ne déclenchent rien** : ils ont la forme de l'action, pas l'action ;
   - **l'écran n'a pas d'état vide** — panier à zéro article, rien n'est prévu — **ni d'état d'erreur ni de chargement** : le réseau qui traîne et le paiement qui refusent n'apparaissent nulle part ;
   - **il n'existe qu'à une largeur**, celle du projecteur ;
   - **aucun mot affiché ne vient de vous** : « Valider » et « Continuer » ne s'écrivent pas pour la même raison, l'un engage un paiement, l'autre remet la commande à demain ;
   - enfin la question qui fait tout le travail : **« qui, dans cette salle, aurait pu dire à l'avance ce que cet écran affiche ? »** Normalement, plus aucune main levée.
5. **On reprend le vote tel quel**, sans rien changer à l'écran. Les mains bougent à peine.

Ce que cette ouverture installe tient en une phrase : **la seule chose sur laquelle la salle avait de l'assurance était la moins vérifiable de toutes.** Vous ne saviez pas si les prix étaient vrais, si les boutons faisaient quelque chose, ni ce qui s'affiche quand le panier est vide. Vous saviez en revanche que c'était bien présenté — et c'est sur cette information que le vote s'est appuyé.

Ce n'est pas une bêtise collective, et ce chapitre ne va pas la punir : c'est une propriété de l'objet. Un croquis ne persuade personne. Une maquette bien typographiée persuade son auteur, et son auteur est justement celui qui doit la vérifier.

Deux choses sont écrites au tableau avec le vote, et volontairement pas dans ce fichier : **le nom de l'outil qui a produit l'écran, et la date de la capture.** Une interface d'outil change plus vite qu'un cours ; ce qui est vrai de la capture du jour ne l'est plus six mois plus tard, et un support écrit ne doit pas faire croire le contraire.

## II. Ce qu'un modèle remplit en silence

Un **modèle** : un programme entraîné sur des exemples, et pas écrit à la main. On lui donne un début, il produit la suite la plus probable. Le plus probable n'est pas le vrai : c'est ce qui reste quand personne n'a décidé.

Une demande d'écran n'est jamais complète : vous décrivez une intention, quelques champs, deux ou trois contraintes. Entre ce que vous avez dit et l'écran affiché, il y a un trou, et le modèle ne s'arrête pas au trou — il le comble, avec ce qui est **plausible**.

| Ce que vous n'aviez pas dit | Ce que l'écran affiche | À qui appartient la décision |
| --- | --- | --- |
| Quelles données afficher | quatre articles, 20,20 €, « en stock », un producteur « depuis 1987 » | la machine |
| Combien de choses à la fois | quatre lignes de produit, alors qu'un panier habituel en fait deux | la machine |
| L'ordre des informations | le prix avant le nom, l'image avant les deux | la machine |
| Les mots | « Valider » à côté de « Continuer » : deux verbes, deux contrats | la machine |
| Ce qu'on peut faire ici | deux boutons, dont un de trop | la machine |
| Ce qui manque à l'écran | rien : tout est rempli, donc rien ne signale une question | la machine, par défaut |

La dernière ligne est la plus importante. Sur une feuille blanche, un trou se voit : c'est une question qui réclame une réponse. Sur un écran généré, le trou est rempli, et **un champ rempli n'est plus une question, c'est une réponse que personne n'a relue.** C'est là que la finition devient un risque : les hypothèses du modèle prennent à l'écran exactement le même poids que vos décisions, mêmes cartes, même ombre, même interlignage. Elles n'ont aucun signe distinctif.

Avec un collègue, l'affaire se règle par une question : « le prix avant le nom, c'est toi ou c'est moi ? » Avec une machine, elle se règle trop tard : vous avez déjà montré l'écran en réunion, et on l'a déjà trouvé beau.

**Le réflexe à installer aujourd'hui** — deux minutes par écran, trois colonnes, et l'on range chaque élément de l'interface :

1. **je l'avais dit** : je peux le redire sans regarder l'écran ;
2. **je ne l'avais pas dit** : la machine a choisi, et son choix se défend ;
3. **je ne l'aurais pas dit comme ça** : la machine a choisi, et ce choix me déplace.

La troisième colonne est la seule qui coûte quelque chose si on la laisse vide.

**Écrire un libellé : un verbe, une action.**

- **Un verbe, une action.** Deux boutons, deux verbes différents : le même verbe sur deux actions promet deux fois le même contrat, et l'un des deux sera cliqué par erreur.
- **Le verbe d'abord, la valeur si elle engage.** « Payer 20,20 € » dit ce qui part et ce qui est débité ; « Valider » laisse le lecteur deviner.
- **Pas de phrase dans un bouton.** Un libellé se lit d'un coup. Au-delà de l'action nommée il se survole : les explications vont autour du bouton, pas dedans.
- **Un mot, une chose.** « Continuer » ici, « Poursuivre » là, « Reprendre » plus bas : trois libellés pour la même action, et le lecteur croit en avoir trois.
- **Le libellé s'entend seul.** Un lecteur d'écran annonce le bouton sans la page autour : « Valider » entendu seul ne dit ni l'action ni ce qu'elle coûte.
- **Voilà pourquoi ce cours en parle.** Ces mots engagent votre action et votre montant. La machine, elle, rend ceux que son corpus voit partout : un libellé se relit comme une facture. Les deux premières se règlent en une phrase ; la troisième se règle en production, quand un utilisateur bute dessus.

## III. La fidélité est un niveau de question

On confond deux échelles. La **fidélité** mesure à quel point un objet *ressemble* à la chose finale ; elle ne dit rien de sa *justesse*. Un écran parfait de ressemblance peut être entièrement faux sur l'intention, et quatre boîtes tracées au feutre peuvent être justes. Chaque niveau de fidélité répond à **une question précise**, et à aucune autre.

| Niveau | Ce qu'il vous oblige à décider | La question qu'il répond | Ce que les gens osent dire | Ce que coûte son abandon |
| --- | --- | --- | --- | --- |
| **Croquis** (feutre, ou ASCII dans un fichier) | l'ordre et le nombre | est-ce le bon écran ? | tout, y compris « ce n'est pas ça » | presque rien : quatre boîtes ne font personne pleurer |
| **Maquette léchée statique** | ordre, nombre, couleurs, polices, espacements, images | est-ce bien présenté ? | surtout de la finition : « j'aime bien », « la photo est belle » | quelque chose : on y a passé du temps, on l'a montré |
| **Prototype cliquable** | tout ce qui précède, plus les liens entre écrans | est-ce le bon chemin ? | sur le chemin, à condition de ne pas regarder la finition | beaucoup : du code et des décisions en dépendent déjà |

Remarquez ce qui change entre la première et la deuxième ligne. Le croquis **oblige à parler de l'idée**, parce qu'il n'offre rien d'autre à regarder : les gens le touchent, le rayent, proposent de le jeter sans aucune gêne. La maquette léchée **déplace la conversation** : il y a désormais des couleurs, des photos, une typographie, et c'est là que portent les remarques. Le fond n'est plus discuté — non pas parce qu'il est bon, mais parce qu'il a disparu sous sa présentation.

Ce n'est pas un travers de caractère chez vos collègues, c'est une propriété de l'objet : **jeter un objet soigné a un coût social que jeter quatre boîtes au feutre n'a pas.** Le silence autour d'une maquette réussie n'est pas un accord.

Le coût d'abandon, lui, ne dépend pas de ce que l'écran contient mais de ce que vous y avez mis : le temps passé, ce que vous en avez déjà dit à d'autres, ce qui en dépend déjà — un deuxième écran bâti dessus, deux captures envoyées, un engagement pris. Il ne cesse pas de grimper au fil de la journée, et il ne redescend jamais tout seul.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#eef2f9','primaryBorderColor':'#3b5b8d','primaryTextColor':'#1f3b5f','lineColor':'#3b5b8d','secondaryColor':'#dbe6f5','tertiaryColor':'#fde8e8','fontFamily':'DejaVu Sans'}}}%%
flowchart LR
    A["Croquis : on discute l'idée"] -->|"abandon presque gratuit"| B["Maquette léchée : on discute la finition"]
    B -->|"abandon coûteux"| C["Prototype cliquable : on discute le chemin"]
    style A fill:#eef2f9,stroke:#3b5b8d
    style B fill:#dbe6f5,stroke:#3b5b8d
    style C fill:#fde8e8,stroke:#b23a3a
```

En découlent trois réflexes qui tiennent ces deux jours : **le niveau de fidélité doit être celui de la question que vous posez.**

- Savoir si l'ordre des informations est bon → un croquis. Une maquette léchée ne répond pas mieux à cette question, elle répond à une autre.
- Savoir si le chemin de l'intention à l'action tient → un prototype cliquable, et seulement là.
- Tester la réaction d'un utilisateur à un panier qu'il reconnaît → la maquette est légitime, à condition de dire à voix haute ce qu'elle ne teste pas.

Une machine change la donne sur un point précis : **elle ne vous propose presque jamais le niveau dont vous avez besoin, elle vous propose le plus coûteux à abandonner, dès la première demande.** Elle vous donne la finition du troisième cran avec les garanties du premier. Ce n'est pas un défaut qu'une meilleure invite corrige : c'est ce qu'elle est, une fabrique d'écrans finis, parce que ce sont des écrans finis qu'on lui a montrés.

Si vous voulez garder la liberté de jeter, **décidez du niveau avant de générer**, et écrivez ce que l'écran n'a pas encore à être.

## IV. Quatre classes de défaut que la finition n'efface pas

« C'est moche » ne se transmet pas : on ne peut ni le donner à corriger à quelqu'un, ni le demander à une machine, ni le vérifier après coup. Nommer une famille de défaut transforme une impression en instruction, et une instruction ça se contrôle. Quatre familles suffisent pour regarder un écran à deux et se comprendre.

| Famille | Ce qu'on regarde | Ce qu'un écran généré fait typiquement | Pourquoi la finition n'y change rien |
| --- | --- | --- | --- |
| **Hiérarchie et groupement** | ce qui est premier, ce qui va ensemble, ce qui est secondaire | tout a la même force : le prix et le nom à la même taille ; un séparateur qui coupe en deux ce qui formait un bloc | Un bel alignement ne dit pas ce qui va ensemble : l'espace blanc est un signe, pas une décoration |
| **Couleur et contraste** | ce que l'œil lit vraiment, et ce que la couleur est seule à porter | texte gris pâle sur fond blanc ; deux gris voisins ; la couleur seule à porter un état | Un texte que tout le monde ne lit pas n'est pas du contenu, et ce n'est pas une affaire de goût |
| **Rythme des espacements** | la régularité qui fait groupement, et se reproduit | 13 px là, 21 px plus bas, 27 px plus loin ; des cartes de hauteurs inégales | « Aéré » n'est pas une règle : une valeur irrégulière ne se reproduit pas et ne se tient pas |
| **Parcours** | le chemin de l'intention à l'action, et ce qui le coupe (le *call to action*) | le bouton visible ne mène nulle part ; deux chemins pour une action ; pas de retour ; rien après la validation | Un bel écran isolé ne dit rien de la suite : un écran n'est jamais seul |

Le **chemin**, dans ce cours, c'est le parcours de l'utilisateur : de son intention à l'action achevée, et reconnue comme telle par celui qui l'a faite. Un écran n'est jamais seul, il est une étape de ce parcours.

Le haut et le bas de cette liste se voient sans être designer. Le milieu se lit dans les valeurs, pas dans le rendu. Le bloc ci-dessous n'est pas un cours de CSS : c'est le même morceau d'écran avant et après, et les deux défauts sont lisibles dans les chiffres.

```css
/* avant : la finition est là, la hiérarchie et le rythme non */
.carte       { padding: 13px; gap: 27px; }
.carte .nom  { font-size: 15px; font-weight: 400; color: #4a5568; }
.carte .prix { font-size: 15px; font-weight: 400; color: #cbd2d9; }
```

```css
/* après : une échelle, un ordre, un contraste */
.carte       { padding: 16px; gap: 16px; }   /* une valeur, pas trois */
.carte .nom  { font-size: 18px; font-weight: 600; color: #1f2933; }  /* le nom d'abord */
.carte .prix { font-size: 16px; font-weight: 500; color: #3b5b8d; }  /* et il se lit */
```

- Vous n'avez pas à devenir typographe aujourd'hui, ni à placer ces valeurs vous-même.
- Ces quatre familles **se montrent du doigt** : elles sont donc transmissibles à un collègue comme à une machine.
- Tout ce qui se nomme se vérifie. C'est le mouvement de ces deux jours.

### A. Comment se fabrique une hiérarchie

La hiérarchie est la première des quatre familles, et celle qu'on nomme le plus vite sans savoir la fabriquer. Un écran sans hiérarchie n'a pas de défaut visible : il a un coût de lecture, et ce coût se paie à chaque visite. Elle se fabrique avec cinq leviers, et pas davantage.

| Levier | Ce qu'il fait | Ce qu'il coûte |
| --- | --- | --- |
| **La taille** | met en avant par la surface occupée | deux tailles suffisent ; la troisième ne hiérarchise plus, elle décore |
| **La graisse** | sépare sans changer le volume | s'efface sur un texte déjà petit |
| **Le contraste de couleur** | attire l'oeil sans rien déplacer | s'épuise vite : deux niveaux, trois au maximum |
| **L'espace** | groupe et sépare sans rien ajouter | le plus discret et le plus efficace : c'est lui qui dit « ceci va avec cela » |
| **La position** | l'oeil entre par le haut et par la gauche | dépend de la largeur ; sur un téléphone, l'ordre change |

La règle tient en une phrase : **on en choisit deux, et ils doivent dire la même chose**. Un prix deux fois plus grand et deux fois plus pâle, ce sont deux leviers qui se contredisent : l'oeil reçoit deux ordres et n'en suit aucun.

**Le test du plissement.** Plissez les yeux jusqu'à ne plus pouvoir lire. Ce qui reste visible est ce que l'écran met en premier. Si ce n'est pas ce que vous vouliez, la hiérarchie est fausse, et aucune finition ne la corrigera. Ce test se fait sur le rendu, pas sur la spec, et il ne demande aucun outil.

**Ce que la machine en fait.** Une machine sans rang explicite traite tous les éléments à la même force : elle applique la moyenne de ce qu'elle a vu, et la moyenne ne hiérarchise rien. Le rang ne se demande donc pas par un adjectif - « mets le prix en avant » -, il s'écrit : ce qui est premier, ce qui est secondaire, ce qui va ensemble. C'est une ligne de la spec, au chapitre suivant, et elle se vérifie ensuite sur le rendu.

### EX-01 - Quatre défauts, quatre familles (10 min, individuel, débrief en salle)

**On vous donne un écran** : `ecran-ex01.html`, remis dans un fichier distribué à chacun, à ouvrir par double-clic. Ce n'est pas celui qui vient d'être projeté : autre page, autres informations, autres défauts. Un écran généré, fini, soigné.

**Ce que vous rendez, en dix minutes** : **quatre défauts, un par famille**, sur quatre lignes au format

```
famille — ce que je vois (à quel endroit) — ce que ça empêche
```

Trois contraintes : une famille par ligne, quatre lignes, quatre familles différentes ; ce qui ne se montre pas du doigt n'est pas recevable — « c'est froid », « je n'aime pas ce bleu » ne passent pas, il faut un endroit de l'écran et un effet ; et **il n'y a rien à corriger, rien à retoucher, rien à régénérer** — cet atelier n'est pas une performance technique, il s'agit de **voir**.

**Avant d'ouvrir la correction**, vérifiez que :

- [ ] mes quatre lignes citent les **quatre familles différentes**, et pas quatre fois la même ;
- [ ] chaque défaut désigne un **endroit** de l'écran, que l'on peut montrer ;
- [ ] chaque ligne dit **ce que ça empêche**, pas seulement ce qui dérange ;
- [ ] je peux défendre chaque ligne à l'oral sans dire « je trouve que ».

<details>
<summary>Voir la correction</summary>

**Éléments attendus.** La qualité ne se juge pas au nombre de défauts trouvés mais à la **forme** de chaque ligne. Un bon rendu ressemble à ceci (exemples de fabrication, à reporter sur l'écran qu'on vous a donné) :

| Famille | Exemple de ligne recevable |
| --- | --- |
| Hiérarchie et groupement | « le prix et le nom sont à la même taille : rien ne dit lequel on lit en premier » |
| Couleur et contraste | « le total est en gris pâle sur blanc : on ne le lit pas au premier coup d'œil » |
| Rythme des espacements | « l'écart entre les éléments d'une liste change à chaque ligne : ils n'ont pas l'air d'appartenir au même bloc » |
| Parcours | « rien n'indique ce qui se passe après la validation : le chemin s'arrête au bouton » |

Sont aussi recevables : une image qui avale le nom de ce qu'on choisit, un séparateur qui coupe une ligne en deux, deux boutons qui proposent la même action, un libellé seul porté par sa couleur, une carte plus haute que sa voisine sans raison.

**Erreurs fréquentes.**

- **Quatre défauts de la même famille**, presque toujours hiérarchie et groupement parce que c'est la plus visible. Le fait est révélateur : on ne voit que ce qu'on sait nommer.
- **Rendre un goût à la place d'un défaut.** « Cette police ne convient pas » n'a ni endroit, ni effet, ni vérification possible : ce n'est pas encore une instruction.
- **Chercher la faute technique.** Un atelier qui passe dix minutes à discuter de *comment* corriger a passé dix minutes sans regarder l'écran.
- **S'arrêter aux défauts qui sautent aux yeux.** Le contraste et le parcours se voient vite ; le groupement et le rythme demandent de faire le tour de la carte, doigt à l'écran.
- **Accuser la machine.** « Elle a mal fait » ne se corrige pas : ce qui compte n'est pas qui a décidé, mais ce que l'écran empêche.

**Ce qu'il faut retenir.** Vous venez de lire un écran sans vous laisser impressionner par sa finition, avec quatre mots d'ordre au lieu d'un sentiment. C'est la compétence de ces deux jours : la finition n'est pas un argument, et un défaut nommé est déjà à moitié corrigé, parce qu'il est devenu transmissible.

</details>

## V. Ce qu'une interface générée rate par construction

Les quatre absences qui suivent ne sont pas des ratés que la génération suivante comblera d'elle-même. Elles tiennent à ce qu'est un écran généré : **une image de logiciel**, pas un logiciel.

| Ce qui manque | Ce que l'écran laisse voir à la place | Ce que ça donne face à un utilisateur |
| --- | --- | --- |
| **Les états** : vide, chargement, erreur, cas limites de données (zéro résultat, un résultat, trois cents, un libellé qui dépasse) | l'état « tout va bien, quatre articles avec photo », le seul qu'on lui a montré | le panier vide affiche une page blanche ; un titre trop long casse la carte ; une connexion lente ne montre rien |
| **La validation** : ce qui est accepté, ce qui est refusé, et ce qu'on dit alors | un formulaire qui ne refuse presque rien, avec ses bordures roses de « champ requis » | un code postal de onze caractères passe, et le refus arrive trois écrans plus loin, ou jamais |
| **La persistance** : ce qui survit au rafraîchissement, au retour arrière, à la semaine suivante | un écran qui a l'air de retenir, parce qu'il affiche des données | on remplit, on change d'écran, on revient : tout est perdu, et rien n'avait été décidé |
| **Le comportement** : ce que fait le clic, le retour arrière, ce que devient une liste qui se vide | une position de bouton, une forme de curseur, une ombre au survol | le bouton « Valider le panier » ne fait rien ; le retour arrière sort de l'application ; personne ne sait ce qui est enregistré |

Pourquoi *par construction*, et non par paresse du modèle ? Parce qu'un modèle a appris sur des **captures d'écrans publiés**, et un écran publié montre son état plein : un état d'erreur est rarement une capture, un panier vide encore moins. Il reproduit ce qui est représenté, et mal ce qui est juste. Les trois dernières lignes, elles, n'existent pas du tout dans une image — rien ne se sauvegarde, ne se refuse, ne s'exécute dans une maquette. Ces trois-là se devinent mal : elles se **décident**. Et une décision qu'on ne prend pas est quand même prise, elle s'appelle « on verra plus tard ».

Un seul point commun à ces quatre absences, et c'est ce qui rend ces deux jours utiles : **elles s'écrivent.** Elles s'écrivent avant de générer, se complètent après, se contrôlent avec des outils qui les trouvent, se prouvent par des traces. Ce chapitre vous a montré un écran qui ne tenait que par sa finition ; les cinq qui suivent écrivent ce qui manque, et le font vérifier.

## VI. Ce que le métier a déjà nommé

Ce cours parle d'écrans, de chemins et de libellés. Le métier a des mots pour ces choses, et vous les entendrez en entreprise comme dans une offre d'emploi. Deux d'entre eux manqueraient à tout ce qui précède, et il faut les poser d'abord.

L'**UX** (*user experience*, l'expérience utilisateur) est ce que quelqu'un **traverse** pour finir son action : ce qu'il comprend, ce qu'il essaie, ce qui l'arrête, et s'il repart avec son panier payé. L'**UI** (*user interface*, l'interface) est ce qu'il **voit et touche** : les écrans, les boutons, les mots dessus. Ce cours travaille l'UI à chaque atelier, et l'UX par un bout : le chemin de l'intention à l'action, et ce qui le coupe. Il ne fait pas la méthode complète, pas d'entretien utilisateur ni de test d'usage avec des gens réels ; ces deux-là se rencontrent dans les cours de conception, ou sur le terrain.

Ces mots viennent en paquets, et avec des règles. Les unes s'appuient sur des mesures publiées, les autres sur aucune, et l'une des plus répétées du web est de celles-là.

**La règle des trois clics** tient en une phrase : aucune information à plus de trois clics. Elle circule depuis au moins *Taking Your Talent to the Web* de Jeffrey Zeldman (2001), qui la relève déjà répandue et sans une seule donnée à l'appui, et à ce jour aucune étude publiée ne l'a étayée. L'étude de Joshua Porter (2003 : 44 utilisateurs, 620 tâches, plus de 8 000 clics comptés) ne trouve aucune corrélation entre le nombre de clics et la réussite : on ne renonce pas plus après trois clics qu'après douze, et la part d'insatisfaits varie peu selon la longueur du chemin. Le Nielsen Norman Group la reprend en 2019. Un contre-exemple est passé dans le folklore du métier : dans *Prioritizing Web Usability* (Jakob Nielsen et Hoa Loranger, 2006), la capacité à retrouver des produits sur un site marchand avait **augmenté de 600 %** après une refonte qui les éloignait pourtant d'un clic - quatre depuis la page d'accueil au lieu de trois. Le gain suit la refonte, pas le clic en plus. C'est précisément ce qui rend la règle intenable : ce n'est pas le nombre d'étapes qui décide, c'est ce que chacune promet.

Compter les clics, seuls, ne dit rien d'utile, et le Nielsen Norman Group le pose pour trois raisons : le nombre dépend de la complexité de la tâche et pas seulement du design ; tous les clics ne se valent pas, ouvrir un accordéon n'est pas charger une page ; et un décompte ne dit pas ce que l'utilisateur fait vraiment, ni où il se perd. Porter, qui a réfuté la règle, le dit autrement : ce qui compte n'est pas le nombre de clics, c'est qu'il retrouve ce qu'il cherche. Ce que la règle voulait protéger existe pourtant, et cela a un nom : le **coût d'interaction**, le temps et l'attention que chaque geste ajoute.

Ce qui tient à la place se vérifie, et ce cours l'entraîne déjà : le **scent informationnel**, ce que le nom d'un lien promet de ce qu'il y a derrière, et sans quoi un chemin long se parcourt à l'aveugle ; le **repérage**, savoir où l'on est et ce qui reste à faire ; et l'arbitrage **profondeur contre largeur** d'une arborescence se mesure du côté du nombre de choix par la **loi de Hick**. Deux mythes du web se contredisent d'ailleurs, pas plus de trois clics et pas plus de sept rubriques principales, et un catalogue un peu fourni ne tient pas les deux sans payer le prix ailleurs : le Nielsen Norman Group a relevé un site municipal new-yorkais où tenir les trois clics menait au 133e lien d'une liste. C'est la raison pour laquelle ce cours préfère un capteur mesuré à une règle héritée.

Les mots que vous rencontrerez, et ce qu'ils mesurent vraiment sur un écran :

| Mot | Ce qu'il mesure vraiment, et ce que ça change sur un écran |
| --- | --- |
| **Coût d'interaction** | le temps et l'attention ajoutés par chaque geste, pas le nombre de clics |
| **Scent informationnel** | ce que le nom d'un lien promet de ce qu'il y a derrière - c'est ce qui fait qu'un chemin long se parcourt sans frustration |
| **Repérage** (*wayfinding*, fil d'Ariane) | si l'utilisateur sait où il est et ce qui lui reste à faire |
| **Affinage progressif** (*progressive disclosure*) | montrer le minimum, donner la suite sur demande : l'état par défaut d'un écran n'est pas l'écran entier |
| **Loi de Hick** | le temps de décision croît avec le nombre de choix, logarithmiquement : passer de 4 à 8 coûte à peu près autant que de 8 à 16 |
| **Loi de Fitts** | le temps pour atteindre une cible selon sa taille et la distance à parcourir - d'où une taille minimale à l'audit : 24 × 24 pixels CSS, WCAG 2.2, critère 2.5.8 |
| **Heuristiques de Nielsen** | dix principes généraux d'utilisabilité : des règles de jugement, pas des contrôles - elles jugent un écran à l'œil, là où une grille de signes sur un fichier donne un verdict rejouable |
| **Loi de Jakob** | l'utilisateur passe l'essentiel de son temps sur d'autres sites et attend la même chose chez vous ; un modèle, lui, rend ce que son corpus voit partout |

Sources de cette section : « The 3-Click Rule for Navigation Is False », Page Laubheimer, Nielsen Norman Group, 11 août 2019 : [nngroup.com/articles/3-click-rule](https://www.nngroup.com/articles/3-click-rule/) ; « Testing the Three-Click Rule », Joshua Porter, 16 avril 2003 : [articles.centercentre.com/three_click_rule](https://articles.centercentre.com/three_click_rule/), l'étude des 44 utilisateurs et des 620 tâches ; *Prioritizing Web Usability*, Jakob Nielsen et Hoa Loranger, New Riders, 2006. Sur ce dernier ouvrage, une précision qui fait partie du cours : le chiffre des 600 % n'a pas été lu dans le livre, il est cité par deux sources secondaires qui s'accordent sur sa formulation ([UX Myths](https://uxmyths.com/post/654026581/myth-all-pages-should-be-accessible-in-3-clicks) et [Fastspot](https://www.fastspot.com/blog/why-the-three-click-rule-wont-improve-your-website)). Une règle qu'on ne peut pas vérifier soi-même se cite avec sa chaîne, pas avec son autorité.

## Aller plus loin

*Facultatif — rien d'exigé pour ces deux jours.*

- **Tenez la colonne « décidé par ».** Pour chaque écran produit aujourd'hui, une seule colonne : *moi* ou *la machine*. Le contenu de cette colonne, ce soir, en dira plus long sur votre pratique que n'importe quel bilan de formation.
- **Les quatre familles ont un vocabulaire** : « échelle d'espacement » pour le rythme, « hiérarchie visuelle » pour l'ordre de lecture, « design token » pour une valeur de couleur ou d'espacement nommée et réutilisée. Ces mots sont repris et définis à l'annexe A ; les connaître suffit à demander une correction précise.
- **Rejouez le vote chez vous.** La prochaine fois qu'un écran vous sera présenté déjà joli, posez la question du panier vide avant de commenter la couleur.

## Points clés

- La finition **tient lieu de substance** : c'est elle qui persuade, et elle persuade d'abord celui qui devrait vérifier.
- Un écran généré est rempli d'**hypothèses sans signe distinctif** : même police, même carte, même poids que vos décisions.
- Le niveau de fidélité doit être **celui de la question posée** ; trop de finition déplace la discussion et fait grimper le coût d'abandon.
- Quatre familles pour nommer un défaut : **hiérarchie et groupement, couleur et contraste, rythme des espacements, parcours**. Ce qui est nommé se transmet et se vérifie.
- **États, validation, persistance, comportement** manquent par construction : voilà les quatre choses qu'il reste à écrire.

## 🧠 Vérifiez vos acquis

*Formatif, jamais noté. Répondez sans relire le chapitre : ce qui compte est de repérer où vous vacillez, pas de faire un sans-faute.*

**1.** Pourquoi une maquette finie est-elle plus risquée qu'un croquis raté ?

- A. Parce qu'elle a demandé plus de temps de mise en forme, et que ce temps investi rend son abandon difficile à justifier devant l'équipe
- B. Parce qu'elle persuade son auteur : sa finition tient lieu de substance
- C. Parce qu'un modèle y accumule davantage de défauts que sur un croquis
- D. Parce qu'un croquis ne se montre pas à un client et qu'on est donc contraint de le retravailler avant de le défendre

**2.** Sur un écran généré, les espacements d'une même carte valent 13, 21 puis 27 px. Quelle famille de défaut ?

- A. Hiérarchie et groupement
- B. Couleur et contraste
- C. Rythme des espacements
- D. Parcours

**3.** Quel groupe de choses manque par construction à un écran généré ?

- A. Étiquettes, icônes, marges et ombres
- B. États, validation, persistance et comportement
- C. Couleurs, polices, bordures et coins arrondis
- D. En-tête, pied de page, titres et fil d'Ariane

**4.** Vous voulez savoir si l'enchaînement de trois écrans est compris par un utilisateur. Quel niveau de fidélité choisir ?

- A. La maquette la plus soignée possible : une idée importante ne se présente pas à l'état de croquis
- B. Un prototype cliquable, puisque c'est l'enchaînement qui est testé, pas la finition d'un écran
- C. Trois croquis posés côte à côte sur la table, sans les relier entre eux
- D. Le code de l'application, puisqu'il contient de toute façon l'écran définitif

**5.** *Question ouverte (2-3 lignes).* Reprenez votre réponse à la question 1 et poussez-la : **pourquoi une maquette ratée mais jolie coûte-t-elle plus cher qu'un croquis raté ?** Dites ce qui, dans ces deux jours, aurait été différent avec un croquis.

<details>
<summary>Vérifier ses réponses</summary>

### Réponses

**1. B.** Sa finition tient lieu de substance : elle persuade, et en premier lieu celui qui devait vérifier.
**Pourquoi :** le temps passé (réponse A) est une raison de plus de ne pas jeter, mais il vient après ; ce qui ferme la discussion avant même qu'elle s'ouvre, c'est qu'un objet soigné n'invite pas à la critique. Une maquette léchée ne contient pas *plus* de défauts (C), elle les rend invisibles ; et un croquis se montre très bien à un client (D), c'est même le meilleur moyen d'obtenir une réaction franche.

**2. C.** Trois valeurs différentes sur le même bloc : rien ne les rattache à une échelle.
**Pourquoi :** le rythme des espacements est ce qui signale l'appartenance — des éléments rapprochés vont ensemble. Une valeur irrégulière donne un écran « aéré » qui ne se reproduit pas et ne se tient pas dans la suite du projet.

**3. B.** Les états, la validation, la persistance et le comportement.
**Pourquoi :** un écran généré est une image de logiciel ; il reproduit l'état plein, celui qu'on lui a montré, et n'a le plus souvent aucun mécanisme qui sauvegarde, refuse ou exécute. Les trois autres groupes sont justement ce qu'une machine génère le mieux, puisqu'on le voit sur toutes les interfaces publiées.

**4. B.** Ce que vous testez est l'enchaînement : il faut pouvoir passer d'un écran à l'autre.
**Pourquoi :** le niveau de fidélité doit être celui de la question posée. Une maquette soignée (A) déplacerait la discussion sur la finition ; trois croquis non reliés (C) ne montrent pas l'enchaînement, précisément ; le code (D) répond à la question, mais au prix de ne plus rien oser changer.

**5.** Attendu : dire qu'une maquette jolie **se défend** alors qu'un croquis se raye — elle a coûté, elle a été montrée, d'autres s'y sont déjà rangés, et la corriger devient une négociation au lieu d'une retouche ; et qu'avec un croquis la discussion aurait porté sur l'ordre et le contenu, c'est-à-dire sur ce qui était réellement en question.
**Pourquoi :** le coût d'une erreur ne se mesure pas à sa taille mais au moment où elle est relevée. La même hypothèse fausse découverte sur un croquis se règle sur place ; découverte sur un écran léché, déjà montré en réunion et déjà copié dans deux autres écrans, elle coûte une négociation, un retard, et souvent son maintien en production, parce que personne n'a voulu la rouvrir.

</details>

---

[Sommaire](Readme.md) · [Chapitre suivant →](02-ecrire-spec-ecran.md)
