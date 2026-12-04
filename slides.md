---
marp: true
theme: default
style: |
  section {background-color: #121114; font-size: 20px}
  h1,h2,h3 {color: #8393f0}
  p,ul,li,td,th {color: #ccc}
  section table {font-size: 0.85em}
  section table td {background-color: #121114}
  section table th {background-color: #272133; font-weight: bolder}
  pre {background-color: #17151a; color: #ccc}
  blockquote {border: 2px green solid; border-left-width: 15px; padding: 0.5em 15px;font-style: italic }
  section.lead {text-align: center}
  section.lead h1 {font-size: 2em}
  section.section {text-align: center}
  section.statement {text-align: center}
  section.exercise {border-top: 10px solid #4a90d9}
  section.correction {border-top: 10px solid #67b26f}
  .card {border: 2px solid #3a3a44; border-radius: 10px; padding: 0.4em 0.8em; margin: 0.3em 0}
  .card-title {font-weight: bolder; color: #8393f0; margin-bottom: 0.2em}
  .card-blue {border-color: #4a90d9}
  .card-pink {border-color: #d966a8}
  .card-green {border-color: #67b26f}
  .card-yellow, .card-amber {border-color: #e8b93e}
  .card-red {border-color: #d9534f}
  .card-purple {border-color: #8393f0}
  .cols-2 {display: grid; grid-template-columns: 1fr 1fr; gap: 1em}
  .cols-3 {display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1em}
  .cols-2 > div, .cols-3 > div {min-width: 0}
  .flex {display: flex}
  .justify-center {justify-content: center; align-items: center}
  .split {display: flex; align-items: center; gap: 1.2em}
  .split-media {flex: 0 0 62%; min-width: 0}
  .split p {flex: 1 1 auto; min-width: 0; font-size: 0.95em}
  .split img {max-width: 100%; max-height: 58vh}
  .media-reduit {display: flex; justify-content: center}
  .media-reduit img {max-height: 310px; width: auto}
  section.intercalaire {text-align: center}
  section.intercalaire ul {display: inline-block; text-align: left; font-size: 0.95em; line-height: 1.45}
  /* La couleur des puces du sommaire vient de la règle p,ul,li plus haut. La redéfinir ici,
     plus spécifique, l'emporterait sur la variante blanche du workflow et donnerait du gris
     clair sur fond blanc. */
paginate: true
header: "Concevoir des interfaces avec l'IA - du besoin au prototype"
footer: "![height:20px](assets/Logo-diginamic-color-blk.png)"
---

<!-- _class: lead -->

# Concevoir des interfaces avec l'IA

## Du besoin au prototype

Deux journées · deux outils · un écran vérifié

---

> « Une maquette générée est plus dangereuse qu'un croquis. »

- Un croquis ne persuade personne ; une maquette bien typographiée persuade son auteur.
- Sa finition tient lieu de substance, et dispense de vérifier.
- Ces deux journées ne vous apprennent pas un outil.
- Elles vous apprennent à rendre l'écran vérifiable, en trois gestes.
- Écrire ce qui doit être vrai. Le faire contrôler par la machine.
- Itérer avec des preuves, puis transmettre en code.

---

## Le programme des deux journées

- **Jour 1 - de la spec à l'audit relancé**
- Chapitre 01 - une maquette finie est un risque
- Chapitre 02 - écrire une spec d'écran
- Chapitre 03 - l'écran par la machine
- Chapitre 04 - les états et l'accès
- **Jour 2 - la transmission, les capteurs, la synthèse**
- Chapitre 05 - le prototype qui devient du code
- Chapitre 06 - tenez l'écran

**QCM en fin de jour 2 : 15 items, une tentative, sans IA. C'est la seule note du cours.**

---

## Les deux outils, et rien d'autre

| Outil | Ce qu'il couvre | Ce qu'on en garde |
|---|---|---|
| Google Stitch | le besoin et le croquis en entrée, la maquette, le prototype cliquable | une archive `.zip` : du HTML, ses styles, une capture |
| Google AI Studio, mode Build | la reprise de ce code : une application qui se clique, un `.zip`, un dépôt Git | un dossier de code, relu hors de l'outil |

- Un seul changement de logiciel sur les deux jours, les deux viennent du même éditeur.
- Les capteurs du dernier chapitre ne sont pas un troisième outil : ce sont des contrôles.

---

## Le compte Google
- Une adresse qui n'est pas une adresse @gmail.com peut être refusée.
- Un compte d'entreprise peut ne pas charger l'application.
- Testez la veille, avec le compte exact que vous utiliserez en séance.
- Ce que vous y tapez est du faux ou du déjà public : pas de client réel, pas de clé.

---

<!-- _class: lead -->

# 01 - Une maquette finie est un risque

> Un croquis ne persuade personne. Une maquette bien typographiée persuade son auteur,
> et son auteur est justement celui qui doit la vérifier.

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Un écran, un vote
- II. Ce qu'un modèle remplit en silence
- III. La fidélité est un niveau de question
- IV. Quatre classes de défaut que la finition n'efface pas
- V. Ce qu'une interface générée rate par construction
- VI. Ce que le métier a déjà nommé

---

## Une question pour commencer

- Vous avez tous ouvert une application dont l'accueil était soigné, et qui cassait au deuxième clic.
- **Levez la main** : qui a déjà validé un écran sans essayer le parcours qui vient après ?
- Ce n'est pas une faute de goût : c'est exactement ce que produit une maquette finie.
- Sur un écran, **à main levée** : qu'est-ce que vous regardez en premier ? Le titre, le prix, ou le bouton ?
- Gardez votre réponse, on y revient dans deux heures.

---

<!-- _class: section -->

# I. Un écran, un vote

---

## A. Montrez l'endroit précis

<!-- Le vote a eu lieu à l'ouverture, sur l'écran projeté : on ne le relance pas ici, on révèle, un repère à la fois. -->

<div class="flex justify-center"><img src="assets/grille-revelation-ecran-panier.svg" alt="Le même écran de panier, avec quatre repères numérotés : 1 sur le badge « En stock » et les étoiles de la première ligne de produit, 2 sur les deux boutons du récapitulatif, 3 sur une bande hachurée collée au bord droit de la fenêtre, 4 sur trois cadres vides en pointillés sous la fenêtre" style="max-height:380px"></div>

<p style="text-align:center;font-size:0.8em"><a href="https://github.com/DiginamicAcademy/cours-ia-conception-interfaces/blob/main/assets/html/ecran-panier.html">Écran testable : github.com/DiginamicAcademy/cours-ia-conception-interfaces - assets/html/ecran-panier.html</a></p>

---

## B. Ce que la révélation montre, point par point

<!-- Le vote a eu lieu à l'ouverture, sur l'écran projeté. On ne le relance pas ici : on révèle, en montrant l'endroit précis. -->

- **La moitié de ce que vous lisez n'existe pas** : les prix viennent du catalogue, mais le stock, la note, le nombre d'avis et la ville du producteur, personne ne les a écrits.
- **Les deux boutons** : la forme de l'action, pas l'action.
- **Aucun état vide, erreur ni chargement** ; une seule largeur.
- **Aucun mot affiché ne vient de vous** : deux verbes, deux contrats.
- « Qui aurait pu dire à l'avance ce que cet écran affiche ? »
- Nom de l'outil et date de capture : écrits au tableau, pas dans le support.

**Le vote reprend, l'écran n'a pas changé : les mains bougent à peine.**

**La seule chose sur laquelle la salle avait de l'assurance était la moins vérifiable de toutes.**

---

<!-- _class: section -->

# II. Ce qu'un modèle remplit en silence

Un modèle est entraîné sur des exemples : il produit ce qui est fréquent. Le fréquent n'est pas le vrai : c'est ce qui reste quand personne n'a décidé.

---

## A. Entre ce que vous avez dit et l'écran affiché, un trou

| Ce que vous n'aviez pas dit | Ce que l'écran affiche | À qui la décision |
|---|---|---|
| Quelles données afficher | quatre articles, 20,20 €, « en stock », « depuis 1987 » | la machine |
| Combien de choses à la fois | quatre lignes, un panier habituel en fait deux | la machine |
| L'ordre des informations | le prix avant le nom | la machine |
| Les mots | « Valider » à côté de « Continuer » | la machine |
| Ce qui manque à l'écran | rien : tout est rempli | la machine, par défaut |

**Un champ rempli n'est plus une question : c'est une réponse que personne n'a relue.**

**Le réflexe à installer :** je l'avais dit / je ne l'avais pas dit / je ne l'aurais pas dit comme ça.

---

## B. Ce qui vient de la base, ce qui n'y est pas

<div class="split">
<div class="split-media"><img src="assets/une-demande-un-ecran-rempli.svg" alt="En haut, la demande « Fais-moi une page e-commerce moderne et épurée pour des produits locaux », une flèche étiquetée la machine, puis un extrait d'écran où sont surlignés le bandeau promotionnel, la photo, le badge « En stock », les étoiles et le nombre d'avis, la ville et l'année du producteur, le sélecteur de quantité. En bas, deux cartouches : « base », avec la ligne du catalogue telle qu'elle existe, et « hors base », avec les éléments de l'écran qui ne viennent d'aucun champ"></div>

Le catalogue ne contient **aucune quantité** : ce panier en a pourtant, donc un total.

**Rien à l'écran ne distingue les nombres qui viennent de la base de ceux qui ont été ajoutés pour remplir le cadre.**
</div>

---

## C. Deux mots, deux contrats

<div class="flex justify-center"><img style="max-height:380px" src="assets/deux-boutons-deux-contrats.svg" alt="Deux boutons de même taille et même forme : à gauche « Valider le panier », sous lequel il est écrit « engage un paiement » ; à droite « Continuer mes achats », sous lequel « remet la commande à demain »"></div>

---

## D. Écrire un libellé : un verbe, une action

- **Un verbe, une action.** Deux boutons, deux verbes différents : le même verbe sur deux actions promet deux fois le même contrat, et l'un des deux sera cliqué par erreur.
- **Le verbe d'abord, la valeur si elle engage.** « Payer 20,20 € » dit ce qui part et ce qui est débité ; « Valider » laisse le lecteur deviner.
- **Pas de phrase dans un bouton.** Un libellé se lit d'un coup. Au-delà de l'action nommée il se survole : les explications vont autour du bouton, pas dedans.
- **Un mot, une chose.** « Continuer » ici, « Poursuivre » là, « Reprendre » plus bas : trois libellés pour la même action, et le lecteur croit en avoir trois.
- **Le libellé s'entend seul.** Un lecteur d'écran annonce le bouton sans la page autour : « Valider » entendu seul ne dit ni l'action ni ce qu'elle coûte.
- **Voilà pourquoi ce cours en parle.** Ces mots engagent votre action et votre montant. La machine, elle, rend ceux que son corpus voit partout : un libellé se relit comme une facture.

---

<!-- _class: section -->

# III. La fidélité est un niveau de question

---

## A. Le même panier, trois fois

<div class="split">
<div class="split-media"><img src="assets/meme-ecran-trois-niveaux-de-fidelite.svg" alt="Trois panneaux posés en crans montants : le panier en croquis tracé à la main, puis en maquette léchée statique avec photo, prix, badge « En stock », étoiles et bouton vert « Valider le panier », puis en prototype cliquable avec un anneau de focus sur le bouton et une seconde fenêtre qui dépasse derrière ; sous les trois, une large flèche étiquetée « ce que jeter coûte »"></div>

**La fidélité mesure la ressemblance, pas la justesse.** Quatre boîtes tracées au feutre peuvent être justes ; un écran parfait de ressemblance peut être entièrement faux.
</div>

---

## B. Chaque niveau répond à une question, et à aucune autre

| Niveau | La question qu'il répond | Ce que les gens osent dire | Ce que coûte son abandon |
|---|---|---|---|
| Croquis (feutre, ASCII) | est-ce le bon écran ? | tout, y compris « ce n'est pas ça » | presque rien |
| Maquette léchée statique | est-ce bien présenté ? | de la finition : « j'aime bien » | quelque chose : on l'a montrée |
| Prototype cliquable | est-ce le bon chemin ? | sur le chemin, sans regarder la finition | beaucoup : du code en dépend |

**Une machine vous propose le plus coûteux à abandonner, dès la première demande.**

**Décidez du niveau avant de générer.**

---

<!-- _class: section -->

# IV. Quatre classes de défaut que la finition n'efface pas

---

## A. Quatre familles pour regarder un écran à deux et se comprendre

| Famille | Ce qu'on regarde | Ce qu'un écran généré fait typiquement |
|---|---|---|
| Hiérarchie et groupement | ce qui est premier, ce qui va ensemble | le prix et le nom à la même taille |
| Couleur et contraste | ce que l'œil lit vraiment | texte gris pâle sur fond blanc |
| Rythme des espacements | la régularité qui fait groupement | 13 px là, 21 px plus bas, 27 px plus loin |
| Parcours | le *call to action* : l'élément où l'utilisateur s'engage, et ce qui le coupe | le bouton visible ne mène nulle part |

Le chemin, dans ce cours, c'est le parcours de l'utilisateur : de son intention à l'action achevée, et reconnue comme telle par celui qui l'a faite. Un écran n'est jamais seul, il est une étape de ce parcours.

**« C'est moche » ne se transmet pas : un défaut nommé devient une instruction, et une instruction ça se contrôle.**

---

## B. Comment se fabrique une hiérarchie

- Cinq leviers, pas davantage : la taille, la graisse, le contraste de couleur, l'espace, la position.
- **On en choisit deux, et ils disent la même chose.** Un prix plus grand et plus pâle, ce sont deux ordres contraires.
- L'**espace** est le plus discret et le plus efficace : c'est lui qui dit « ceci va avec cela ».
- **Test du plissement** : plissez les yeux jusqu'à ne plus lire ; ce qui reste est ce que l'écran met en premier.
- Sans rang écrit, la machine applique la moyenne de ce qu'elle a vu : la moyenne ne hiérarchise rien.
- Le rang est **une ligne de spec**, pas un adjectif.

---

<!-- _class: exercise -->

## EX-01 - Quatre défauts, quatre familles (10 min, individuel)

- Un autre écran que celui qui vient d'être projeté : même entreprise, autre page, autres défauts.
- Quatre défauts, un par famille, sur quatre lignes.
- Les quatre familles — hiérarchie et groupement · couleur et contraste · rythme des espacements · parcours.

```text
famille — ce que je vois (à quel endroit) — ce que ça empêche
```

- Il faut un endroit de l'écran et un effet : « c'est froid » ne passe pas.
- **Rien à corriger, rien à retoucher, rien à régénérer :** il s'agit de voir.

---

<!-- _class: correction -->

## EX-01 - Correction

La qualité ne se juge pas au nombre de défauts trouvés mais à la **forme** de chaque ligne.

| Famille | Exemple de ligne recevable |
|---|---|
| Hiérarchie et groupement | « le prix et le nom sont à la même taille : rien ne dit lequel on lit en premier » |
| Couleur et contraste | « le total est en gris pâle sur blanc : on ne le lit pas au premier coup d'œil » |
| Rythme des espacements | « l'écart entre les lignes du panier change à chaque ligne : les articles n'ont pas l'air d'appartenir au même bloc » |
| Parcours | « rien n'indique ce qui se passe après la validation : le chemin s'arrête au bouton » |

*Exemples de fabrication, à reporter sur l'écran qu'on vous a donné.*

**Erreur fréquente : quatre défauts de la même famille.** On ne voit que ce qu'on sait nommer.

---

<!-- _class: section -->

# V. Ce qu'une interface générée rate par construction

---

## A. Quatre absences qui ne sont pas des ratés

| Ce qui manque | Ce que l'écran laisse voir à la place | Face à un utilisateur |
|---|---|---|
| Les états : vide, chargement, erreur, cas limites | l'état « tout va bien, quatre articles avec photo » | le panier vide affiche une page blanche |
| La validation | un formulaire qui ne refuse presque rien | un code postal de onze caractères passe |
| La persistance | un écran qui a l'air de retenir | on revient : tout est perdu |
| Le comportement | une position de bouton, une ombre au survol | le bouton « Valider le panier » ne fait rien |

**Une image de logiciel, pas un logiciel :** ces absences ne se devinent pas, elles se décident.

**Elles s'écrivent, se complètent, se contrôlent, se prouvent par des traces.**

<!-- 17 diapositives · ~12 min de projection (jour 1 : créneau 30 min, atelier EX-01 joué) · exercices projetés : EX-01 (énoncé + correction) · aucune diapositive statement : la ligne « la seule chose sur laquelle la salle avait de l'assurance était la moins vérifiable de toutes » tient en fin de diapo 3 pour rester dans le budget, à promouvoir en statement si l'assemblage a de la marge -->

---


## B. Panier Local, le sujet d'étude

- Des paniers composés par des producteurs du département, retirés le jeudi.
- Une vingtaine de producteurs, qui envoient leurs produits par courriel, photo, vocal ou papier.
- Six points de retrait tenus par des bénévoles.
- La refonte part d'une usure : deux producteurs ont cessé d'envoyer quoi que ce soit.
- Règle avant la réunion : l'écran ne promet que ce que la base sait tenir.

La fiche est fournie, on ne la refait pas — on l'ouvre quatre fois sur les deux jours.

---

## C. Trois personnes, trois contraintes que l'on peut vérifier

| Qui | Ce qui le bloque | Ce que ça rend vérifiable |
|---|---|---|
| Nadia, achète pour deux | ne distingue plus une ligne de la suivante | agrandissement et clavier : recherche, résultat, panier sans la souris |
| Youssef, tient un point de retrait | ne sait pas ce qui sort cette semaine | tablette posée, gants aux mains : rien au survol, un seul appui |
| Awa, commande depuis sa remorque | ne sait plus si sa commande est partie | réseau par coupures : dire si l'écran attend ou s'il a perdu |

---

## D. L'écran des deux jours : recherche, résultats, panier

| Dans le champ | Hors champ |
|---|---|
| ce que l'on tape, et ce que cela donne | le paiement |
| la liste des résultats et ce que chaque ligne montre | les comptes |
| ce qui restreint ou ordonne cette liste | la fiche produit détaillée |
| le panier, et ce que l'écran dit quand il n'a rien à montrer | l'espace producteur |

- La base ne sait pas : quantités, avis, classements, comptes, images, localisation.
- Une ligne d'écran qui parle de l'une de ces choses est une ligne qui invente.
- Au moins trois objets devront se tenir par un clic, au clavier, dans les deux sens.

---

## E. Ce que ces deux jours laissent derrière elle

- Une spec en trois blocs, dans un fichier versionné, avec sa frontière écrite.
- Un écran généré et ses quatre états : vide, chargement, erreur, cas limites.
- Un rapport d'audit d'accessibilité, et la relance qui l'a corrigé, valeurs relevées.
- Un prototype cliquable et le dossier de code, ouvert en local.
- Les traces : un commit pour la demande, un pour la sortie, les captures datées.

Un travail individuel, mené en salle — et rien de tout cela ne porte sur l'apparence.

---

<!-- _class: section -->

# VI. Ce que le métier a déjà nommé

---

## A. L'UX, l'UI, et une règle qu'aucune mesure n'a étayée

- **UX** (*user experience*) : ce que quelqu'un **traverse** pour finir son action - ce qu'il comprend, ce qu'il essaie, ce qui l'arrête, et s'il repart avec son panier payé.
- **UI** (*user interface*) : ce qu'il **voit et touche** - les écrans, les boutons, les mots dessus.

Ce cours travaille l'UI à chaque atelier, et l'UX par un bout : le chemin de l'intention à l'action, et ce qui le coupe. Pas d'entretien utilisateur, pas de test d'usage avec des gens réels - la méthode complète est ailleurs.

Ces mots viennent avec des règles. L'une des plus répétées du web n'a jamais été étayée par une mesure publiée.

---

## B. La règle des trois clics : aucune donnée publiée

« Aucune information à plus de trois clics » - un mot d'ordre déjà répandu, relevé chez Zeldman, *Taking Your Talent to the Web* (2001), sans une seule donnée, et à ce jour aucune donnée publiée.

- Joshua Porter (2003 - 44 utilisateurs, 620 tâches, plus de 8 000 clics) : aucune corrélation entre clics et réussite. On ne renonce pas plus à 3 qu'à 12.
- *Prioritizing Web Usability* (Nielsen et Loranger, 2006) : +600 % pour retrouver un produit, après une refonte qui comptait un clic de plus. Le gain vient de la refonte, pas du clic. Chiffre cité, pas lu.
- Deux mythes se contredisent : pas plus de trois clics, et pas plus de sept rubriques. Un catalogue un peu fourni ne tient pas les deux sans payer le prix ailleurs - le 133e lien d'une liste.

Compter les clics, seuls, ne dit rien d'utile : cela dépend de la tâche, tous les clics ne se valent pas, et un décompte ne dit pas où l'on se perd. Ce qui tient porte un nom - le **coût d'interaction**, et le **scent informationnel**.

---

## C. Les mots que vous rencontrerez

| Mot | Ce qu'il mesure vraiment, et ce que ça change sur un écran |
|---|---|
| Coût d'interaction | le temps et l'attention de chaque geste, pas les clics |
| Scent informationnel | ce que le nom d'un lien promet de ce qu'il y a derrière |
| Repérage (*wayfinding*) | savoir où l'on est et ce qui reste à faire |
| Affinage progressif | le minimum d'abord, la suite sur demande |
| Loi de Hick | le temps de décision croît avec le nombre de choix, mais logarithmiquement |
| Loi de Fitts | le temps pour atteindre une cible selon taille et distance (24 × 24 px CSS à l'audit) |

Les dix heuristiques de Nielsen sont des règles de jugement, pas des contrôles : elles jugent un écran à l'œil, nos huit signes jugent le fichier avec un verdict rejouable. La **loi de Jakob** rappelle que l'utilisateur arrive avec les habitudes des autres sites - et la machine, avec la fréquence des autres écrans.

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, projetés tels quels,
     une seule diapo. Consigne de Robin du 03/12 01:39 (un vrai récap, pas de diapo de
     correction). L'auto-quiz du chapitre (4 QCM + 1 ouverte) garde sa forme dans le PDF
     et n'est pas projeté. -->

## Ce que vous gardez - la maquette

- La finition **tient lieu de substance** : c'est elle qui persuade, et elle persuade d'abord
celui qui devait vérifier.
- Un écran généré est rempli d'**hypothèses sans signe distinctif** : même police, même carte,
même poids que vos décisions.
- Le niveau de fidélité doit être **celui de la question posée** ; trop de finition déplace la
discussion et fait grimper le coût d'abandon.
- Quatre familles pour nommer un défaut : **hiérarchie et groupement, couleur et contraste, rythme
des espacements, parcours**. Ce qui est nommé se transmet et se vérifie.
- **États, validation, persistance, comportement** manquent par construction : voilà les quatre
choses qu'il reste à écrire.

---

<!-- _class: lead -->

# 02 - Écrire une spec d'écran

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Le triptyque : ce que votre demande doit couvrir
- II. Ce qu'une contrainte interdit d'inventer
- III. Un artefact vaut mieux qu'un adjectif
- IV. Les critères d'acceptation d'un écran, et une définition de fini
- V. La spec est un fichier versionné, pas un message

---

<!-- _class: statement -->

Une spec d'écran ne décrit pas un goût : elle écrit ce qui doit être vrai — et se vérifie.

---

## Combien de décisions dans cette phrase ?

- « Fais-moi une page produit moderne. »
- Comptez ce que cette phrase laisse à la machine : l'ordre des blocs, les champs affichés, les couleurs, la largeur, les états.
- **À main levée** : trois décisions ? sept ? plus de quinze ?
- Celles que vous ne prenez pas, la machine les prend - et sans vous prévenir.
- Le chapitre tient dans ce comptage : une demande qui ne décide rien délègue tout.

---

<!-- _class: section -->

## I. Le triptyque : ce que votre demande doit couvrir

---

## A. Une machine ne devine pas, elle remplit

- Ce que vous laissez vide ne reste pas vide : il se remplit de **ses** hypothèses.
- Une demande incomplète ne produit pas un écran incomplet : elle produit un écran **complet**.
- Bien typographié, et chaque manque devenu une décision prise sans vous.
- On ne rattrape pas en ajoutant ce qui manquait : on rattrape en défaussant ce qui a été décidé.

---

## B. Trois blocs, dans cet ordre

| Bloc | Ce qu'il contient | Ce qu'il coupe |
| --- | --- | --- |
| **1. Surface produit** | données affichées et leur provenance, actions, ordre de lecture | un modèle de données qui n'existe pas, un champ non demandé |
| **2. Contexte d'usage** | qui, sur quel matériel, dans quelle situation, ce qu'il vient faire d'abord | un public, une taille d'écran, une urgence |
| **3. Contraintes et goût** | contraintes dures, références de style : un écran qui existe, une capture datée | un design system, une palette, un niveau d'accessibilité |

Un bloc absent ne rend pas l'écran plus simple : il rend **une décision orpheline**.

---

## C. Le triptyque, et sa quatrième flèche

<div class="split">
<div class="split-media"><img src="assets/triptyque-et-quatrieme-fleche.svg" alt="Diagramme : trois boîtes — Bloc 1 Surface produit, Bloc 2 Contexte d’usage, Bloc 3 Contraintes et goût — pointent chacune par une flèche pleine vers une seule boîte, Écran. Une quatrième boîte, couleur brique, porte « Ce que personne n’a décidé : le modèle le prend » ; une flèche en pointillés, plus épaisse, part d’elle, longe le bas du schéma, remonte et entre elle aussi dans l’écran. Elle est étiquetée « là où un bloc est silencieux »."></div>

Retenez la dernière flèche : elle entre dans l'écran par là où un bloc est silencieux.
</div>

---

## D. Le triptyque n'est pas une longueur

```text
Fais-moi une page e-commerce moderne et épurée pour des produits locaux.
```

- Une demande courte qui couvre les trois blocs bat une page qui n'en couvre qu'un.
- Un texte n'est muet que de ce qu'il **croit évident**.
- L'évident : l'endroit précis où le modèle choisit à votre place.

---

<!-- _class: section -->

## II. Ce qu'une contrainte interdit d'inventer

---

## A. La même demande, mesurée

Mesure publiée par **Vercel en décembre 2025**, sur ses propres outils : mesure de fournisseur, méthode non publiée.

| | demande explicite | demande vague |
| --- | --- | --- |
| Temps de génération | ≈ 1 min 19 s | ≈ 1 min 38 s |
| Lignes produites | ≈ 443 | ≈ 595 |
| Défauts relevés ensuite | — | recherche non fonctionnelle, panier mort, pas de responsive |
| Rattrapage | — | 1 à 2 prompts |

- La demande vague n'est **ni plus rapide ni plus légère**.
- Les lignes en plus **sont l'invention** : des décisions que personne n'a prises.
- Un prompt de correction est une contrainte que vous écrivez **après coup**.

---

## B. Si je retire cette ligne, qu'est-ce que la machine aurait choisi à la place ?

- « À peu près la même chose » → la ligne est **décorative** : elle ne protège rien.
- « Autre chose, et je sais quoi » → la ligne est une **contrainte** : gardez-la.
- « Je ne sais pas » → ce n'est pas la machine que vous ne connaissez pas, **c'est votre écran**.
- C'est la plus utile des trois réponses, et la seule que les demandes laissent passer.

---

## C. Des contraintes qui travaillent

| Ce que vous écrivez | Ce que cela interdit |
| --- | --- |
| les largeurs utilisables sont nommées, et ce qui bouge à chacune | inventer un point de rupture, ou n'en faire aucun |
| l'ajout au panier se fait sans quitter la liste, panier visible | une navigation, une fenêtre modale, un panier qui ne répond pas |
| aucun composant graphique nouveau | une bibliothèque, un style, une dépendance |
| niveau attendu : RGAA 4.1.2 (référentiel d'accessibilité) | laisser le modèle à la moyenne de soin de son corpus |
| la liste est vide : voilà l'écran | inventer un état vide, ou n'en montrer aucun |

**Breakpoints** les plus répandus, par appareil : téléphone jusqu'à 575 px de large, tablette de 576 à 991, ordinateur à partir de 992 - les découpes de Bootstrap 5 (576, 768, 992, 1200, 1400), reprises par la plupart des bibliothèques.

La dernière ligne n'interdit pas : elle **prescrit** ce qui, sans elle, n'aurait jamais existé.

---

<!-- _class: section -->

## III. Un artefact vaut mieux qu'un adjectif

---

## A. Un adjectif n'est pas une information, c'est une direction

| Adjectif | Ce que la machine entend | L'artefact qui le remplace |
| --- | --- | --- |
| « moderne » | grands blancs, coins arrondis, ombres douces, une police | une capture d'un écran réussi, **datée**, + ce que vous en gardez |
| « épuré » | peu d'éléments, donc des informations hors du champ | la liste nommée de ce qui reste visible sans défiler |
| « aéré » | espacements larges, donc moins de lignes utiles | le croquis de la densité voulue |
| « dans la continuité de l'existant » | une palette qui ressemble | le fichier, le composant ou la fiche qui font foi |

Chacun résout le mot avec **sa propre moyenne** — et vous ignorez avec laquelle.

---

## B. Un même mot, trois écrans

<div class="split">
<div class="split-media"><img src="assets/un-adjectif-trois-ecrans.svg" alt="En haut, le mot « épuré ». Trois flèches le relient à trois fenêtres légendées Personne 1, Personne 2 et Personne 3, dessinées en blocs gris sans contenu : la première garde six lignes dont les informations secondaires sont en pointillés, la deuxième deux lignes complètes puis un vide et quatre lignes en pointillés, la troisième quatre lignes décalées à gauche avec une colonne et un bloc d’action en pointillés. Le pointillé marque ce que l’écran ne montre plus."></div>

Le mot est le même ; trois personnes l'ont reçu, trois écrans sont sortis.
</div>

---

## C. Trois artefacts, par effort croissant

- **Le croquis** : au feutre, ou en ASCII directement dans le fichier de spec.
- Il vit dans la spec, se relit dans un diff, se versionne avec elle.
- **La capture** : datée, nommée, avec « ce que j'en garde » et « ce que je n'en veux pas ».
- Sans ces deux lignes la capture invite à copier ; avec, elle est un **contrat**.
- **L'écran existant** : ne le décrivez pas, **donnez le fichier**.
- Un chemin est vérifiable ; un adjectif ne l'est jamais.

---

<!-- _class: section -->

## IV. Les critères d'acceptation d'un écran, et une définition de fini

---

## A. La forme d'une assertion vérifiable

- **Ce qui doit être vrai** : une phrase qui se dit vraie ou fausse, jamais un goût.
- **Comment on le vérifie** : à l'œil sur le rendu, ou par une commande.
- **Ce qui le prouve** : une sortie de commande, une capture datée, un diff.

> Étant donné un panier vide, quand j'ajoute un produit, alors l'en-tête affiche un article et je reste sur la liste.

---

## B. Les cinq familles : écrites, ou pas

| Famille | Ce qui ne vérifie rien | Ce qui se vérifie |
| --- | --- | --- |
| **Données affichées** | un prix affiché | le prix est lu sur la fiche produit avec son unité, jamais calculé par l'écran |
| **Actions possibles** | l'action est listée, pas la suite | l'ajout garde l'utilisateur sur la liste et met l'en-tête à jour |
| **Responsive** | « c'est responsive » | les largeurs visées sont nommées, et **ce qui se déplace** à chacune |
| **États** | l'état où tout marche | vide, chargement, erreur, cas limites : demandés |
| **Ce qui a été inventé** | rien n'est listé | « tri par pertinence ajouté : non demandé, à valider ou retirer » |

Un rendu ne montre **qu'un seul état, en général**. Les quatre entrent ici, ou n'existeront jamais.

---

## C. Le responsive, ce sont des colonnes qui changent de nombre

```html
<div class="col-12 col-md-6 col-lg-4">une carte</div>
```

- Ce qui les applique : une règle `@media` dans la feuille de style, `@media (max-width: 768px) { ... }`.
- Deux jeux de nombres : les paliers du framework décident où la grille se déplace ; 375, 768, 1280 et 1920 px sont les largeurs où l'on travaille, jamais des appareils.
- La grille de composition compte 4 colonnes sur téléphone, 8 sur tablette, 12 sur ordinateur ; celle de Bootstrap en garde **12 partout** : seul change le nombre qu'un bloc en occupe.
- Un seul HTML, une seule feuille, aucune page dupliquée : c'est cela, le responsive.
- Pour le montrer : `assets/html/responsive-colonnes.html` dans le dépôt, ouvert en double-clic ; ses boutons forcent 375, 768 et 1280 px sans toucher à la fenêtre.

---

## D. Une définition de fini qui n'est pas une opinion

```bash
# le rendu passe le validateur HTML
npx html-validate rendus/02-recherche-produits/index.html   # attendu : aucune erreur

# toute image porte une alternative textuelle
grep -o '<img' rendus/02-recherche-produits/index.html | wc -l
grep -o 'alt='  rendus/02-recherche-produits/index.html | wc -l   # attendu : égaux
```

- C'est du bricolage : une définition de fini n'a pas besoin d'être élégante.
- Ce que la commande n'atteint pas reste à votre main, **et s'écrit comme tel**.
- S'en remettre à l'impression générale : c'est ce qui vous a menti au chapitre 01.

---

<!-- _class: section -->

## V. La spec est un fichier versionné, pas un message

---

## A. Où vit votre spec décide de tout le reste

- Dans une conversation elle meurt : trois semaines plus tard, **qui a décidé ça ?**
- Dans le dépôt elle devient un objet **relisible**, un objet **à différentiel**, une **trace**.
- Personne ne relit une conversation ; tout le monde relit un diff.
- Elle vit à côté du code qu'elle commande : `specs/02-recherche-produits.md`, `rendus/02-recherche-produits/`.

```bash
git add specs/02-recherche-produits.md
git commit -m "spec: recherche produits, etats et definition de fini"

git add rendus/02-recherche-produits/
git commit -m "gen: rendu brut recherche produits (sortie d'outil, non relu)"
```

*Sortie d'outil, non relu* : six mois plus tard, ce sera votre seule preuve.

---

<!-- _class: exercise -->

## EX-02 - La même demande, deux fois (30 min, individuel)

*Panier Local. L'écran : la recherche de produits et son panier.*

- **Étape 1 (5 min)** — la demande la plus naturelle du monde, sur une ligne. Vous ne la corrigez pas.
- **Étape 2 (10 min)** — la **même** demande, en trois blocs. Un croquis ASCII compte pour une ligne ; **deux** croquis valent mieux qu'un : deux hiérarchies, celle que vous retenez et celle que vous écartez.
- **Étape 3 (5 min)** — la spec part **au dépôt, seule**, avant toute génération : `git add specs/` puis `git commit`.

Vos deux demandes portent sur le **même** écran, au mot près. N'empruntez pas l'exemple du chapitre : c'est votre écran.

---

<!-- _class: exercise -->

## La grille — à remplir sur ce que vous voyez

| Point comparé | Rendu de la demande vague | Rendu de la demande en trois blocs |
| --- | --- | --- |
| Données affichées (lesquelles, d'où) | | |
| Actions possibles (et ce qui se passe après) | | |
| Hiérarchie (ce qui est vu en premier, et par quel levier) | | |
| Responsive (quelles largeurs, ce qui se déplace) | | |
| États (vide, chargement, erreur, cas limites) | | |
| Ce qui a été inventé (décisions non demandées) | | |

Une case « inventé » se remplit **même si le résultat vous plaît** : la question n'est pas « est-ce joli », mais **qui a décidé**.

---

<!-- _class: correction -->

## Correction — deux colonnes qui se distinguent

- À gauche : des produits et des prix, mais l'**unité de vente** inventée ou disparue.
- Un bouton d'ajout sans effet visible, une recherche **décorative**.
- Une colonne unique par habitude : aucune largeur visée n'est nommée.
- L'état par défaut seulement : une liste pleine et connectée.
- Une longue liste d'inventions : promotions, avis, tri par pertinence, comptes, newsletter.
- À droite, ce qui reste non demandé est **listé** : cela devient une décision à prendre.

La colonne de gauche n'est pas un échec de la machine : c'est **l'inventaire de vos silences**.

---

<!-- _class: correction -->

## Les erreurs fréquentes

- **Réécrire la même phrase en plus long** : trois fois plus de mots, un seul bloc.
- **Remplir la grille d'après la spec**, pas d'après le rendu affiché.
- **Laisser vide « ce qui a été inventé »** à gauche : case vide = vous n'avez pas cherché.
- **Compter le croquis comme un ornement** : sans ordre de lecture ni ce qui reste visible, il a illustré.
- **Chercher la plus belle spec** : le critère est *quelle invention cette ligne a-t-elle empêchée ?*

<!-- 26 diapositives · ~20 min de projection (jour 1 : créneau 50 min, atelier EX-02 joué, grille remplie au tableau) · exercices projetés : EX-02 (énoncé 2 diapos : consignes + grille ; correction 2 diapos : attendu + erreurs fréquentes) -->

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, une seule diapo.
     Consigne de Robin du 03/12 01:39. -->

## Ce que vous gardez - la spec

- Une machine ne devine pas, elle **remplit** : tout silence de la demande est une décision prise
sans vous.
- Le triptyque - surface produit, contexte d'usage, contraintes et goût - **n'est pas une question
de longueur** : chacun des trois coupe une couche différente de l'invention.
- Une contrainte se juge à ce qu'elle **supprime d'hypothèses**. Le test : si je retire cette ligne,
qu'aurait choisi la machine ?
- Un **artefact bat un adjectif** : un croquis, une capture datée avec ce que l'on garde et ce que
l'on écarte, le fichier de l'écran à continuer.
- Un écran se reçoit sur des **critères**, pas sur une impression générale - et au moins un critère
se vérifie par une commande.
- La spec **vit dans le dépôt**, en deux commits distincts : ce qui a été demandé, puis ce qui en
est sorti.

---

<!-- _class: lead -->

# 03 - L'écran par la machine

> Ce qui sort d'ici n'est pas un résultat, c'est **une hypothèse très bien présentée**.

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Ce qu'on vérifie avant d'ouvrir l'outil
- II. La charte graphique
- III. Ce qu'on lui donne
- IV. Ce qui en sort
- V. Itérer avec des preuves

---

## Ouvrez un écran que vous utilisez tous les jours

- Comptez ses **couleurs**, ses **tailles de texte**, ses **familles de police**.
- **À main levée** : trois couleurs ou moins ? plus de six ?
- Une seule police, ou trois ?
- Ce que vous venez de compter s'appelle une charte graphique : celle de quelqu'un d'autre, appliquée sans avoir été lue.
- Le chapitre en écrit une, la vôtre, en cinq listes.

---

<!-- _class: section -->

# I. Ce qu'on vérifie avant d'ouvrir l'outil

---

## A. Le compte est le vôtre, et on le teste la veille

Le centre ne fournit pas de compte : le chapitre se joue sur le vôtre, et un compte qui refuse l'outil coûte le quart d'heure le plus cher de la séance.

- **La veille**, ouvrez l'outil avec le compte exact que vous aurez en séance, pas celui qui est déjà ouvert sur le poste.
- Vérifiez qu'un écran se **génère** : une page d'accueil qui s'affiche ne prouve rien.
- Une adresse hors `gmail.com`, ou un compte rattaché à l'espace d'une entreprise, peut être **refusée** sans le dire clairement.
- À l'entrée de l'atelier, chacun **relève** ce que son compte autorise ce jour-là, et le note avec sa date.
- La politique de données se lit **soi-même**, avant d'avoir écrit, et se date dans le dépôt.
- **Rien de réel, rien de nominatif** dans un générateur : ni client, ni participant, ni clé API.

---

## B. Le repli n'est pas une consolation

- Votre poste n'ouvre pas l'outil : vous travaillez **sur la sortie d'un voisin**.
- Vous menez la relecture en quatre axes et remplissez la fiche de contrôle.
- Vous écrivez les relances, celui qui a l'outil les joue.
- Vous gardez chacune d'elles dans votre dépôt.
- L'avoir produite de ses propres clics ne garantit rien : vu au chapitre 01.

**Une barrière payante se remplace, elle ne se contourne pas** : ni achat, ni second compte.

---
<!-- _class: section -->

# II. La charte graphique

---

## A. Ce qu'elle fixe

Un **document de référence** : l'identité visuelle d'une marque, et les règles d'emploi de ses éléments.

| Ce qu'elle fixe | Ce qu'on y lit concrètement |
|---|---|
| Le logo, ses versions, sa zone de protection | la version horizontale, la version seule, ce qu'on ne colle jamais dessus |
| Les couleurs, leurs codes et leurs rôles | hexadécimal, RVB, CMJN, et laquelle porte une action |
| Les typographies et la hiérarchie | une famille pour les titres, une pour le texte, les tailles relatives |
| Les éléments graphiques | formes, icônes, illustrations, style de photo, ce qui est proscrit |
| La grille et les espacements | marges, nombre de colonnes, pas d'espacement |
| Le ton | ce qu'on écrit, et ce qu'on n'écrit pas |

---

## B. Trois objets voisins, trois métiers différents

- L'**identité visuelle** est la matière : le logo, les couleurs, les typographies.
- La **charte graphique** est la règle qui encadre cette matière : où, comment, avec quoi, et ce qui est interdit.
- Le **design system** est l'outillage d'un produit : des composants (bouton, champ, carte), leurs états, et les valeurs qui les font tenir ensemble.
- Recouvrement, pas hiérarchie : le design system reprend de la charte ce qui s'outille, et y ajoute les composants et le code.
- Ce qui tranche : la charte se lit, le design system s'installe.

---

## C. Le design system que l'outil apporte avec lui

- Un projet Stitch porte un **thème** - mode de couleur, polices, arrondis - appliqué à toutes ses pages, sans être répété dans le prompt.
- Vous ne l'avez pas décidé : sans votre charte, l'écran applique les valeurs de l'outil.
- Ce thème s'exporte en **`DESIGN.md`** : les jetons et les raisons de chaque choix, en markdown lisible par un agent.
- Dans le contexte du projet, il vaut pour toutes les pages ; versionné dans le dépôt, il date chaque changement de valeur.
- Exporté tel quel, il décrit les décisions de l'outil. L'atelier écrit les vôtres.

---

## D. Le logo : versions, taille, zone de protection

- Plusieurs **versions** : horizontale, empilée, symbole seul (favicon, avatar), monochrome, inversée pour fond sombre. La charte dit laquelle va où.
- Une **taille minimale**, en pixels à l'écran et en millimètres pour l'imprimé : en dessous, le nom devient illisible et les détails se bouchent.
- Une **zone de protection** sur les quatre côtés, exprimée dans une unité du logo - la hauteur d'une lettre du nom, par exemple.
- C'est ce qui empêche le titre d'un écran de venir coller la marque.
- Une génération redessine le logo de mémoire et l'étire pour remplir une case : ces trois règles sont exactement ce qu'elle ignore.

---

## E. Le logo : ce qu'on n'a pas le droit d'en faire

- **Déformer** : étirer ou comprimer pour remplir une case, changer les proportions.
- **Recolorer** hors des versions prévues, ou ajouter dégradé, ombre, contour.
- **Recomposer** : déplacer le symbole, changer la police du nom, réécrire le nom à côté.
- **Poser sur un fond non autorisé** : photo, motif, couleur d'accent.
- **Utiliser une capture d'écran** quand le fichier vectoriel existe.
- Chaque ligne se vérifie sur le rendu, sans jugement de goût : c'est ce qui rend une charte utilisable.

---

## F. Les couleurs : deux ou trois, jamais l'arlequin

- **Le blanc et le noir ne sont pas des couleurs** : deux neutres, les extrémités de la même échelle, jamais comptés dans la palette.
- **Une couleur d'accent, deux neutres, et l'on s'y tient.**
- Six teintes saturées ne rendent pas un écran plus riche : elles le rendent bruité.
- **Effet arlequin** : chaque bloc a sa couleur, donc plus aucune couleur ne signale quelque chose.
- Les neutres ne se comptent pas : fond, surface, texte et ses deux niveaux sont une même teinte à plusieurs valeurs de clarté.
- Ce qui compte est le nombre de couleurs qui **veulent dire quelque chose**.

---

## G. Trois questions suffisent à fixer une palette

- **Quel fond, quelle surface dessus ?** La même teinte à deux valeurs : page légèrement grise et cartes blanches, ou l'inverse.
- **Quelle couleur de texte, et ses niveaux ?** Principal, secondaire, tertiaire. Bootstrap 5.3 : les deux derniers sont le premier à 75 % et 50 % d'opacité.
- **Quel accent, et à quoi sert-il ?** L'action principale, rien d'autre. Une alerte a sa propre couleur et ne sert qu'à alerter.
- **Ni noir pur ni blanc pur** : Bootstrap écrit son texte en `#212529`, pas en `#000` ; un fond sombre se pose en `#121114`. On descend d'un cran des deux côtés.
- La charte donne les **codes** (hexadécimal, CMJN) et les **couples fond et texte autorisés**.
- Et elle interdit à la couleur de porter seule une information : un rouge sans mot ni icône disparaît pour qui ne distingue pas le rouge.

---

## H. La signification des couleurs - des conventions, pas des lois

- **Il n'existe pas de dictionnaire universel** : une même teinte change de sens avec la culture, l'époque et le contexte.
- **Rouge** : danger et erreur dans une interface occidentale, chance et fête en Chine. **Blanc** : deuil dans une partie de l'Asie de l'Est, pureté ailleurs.
- La revue de référence en psychologie de la couleur (Elliot et Maier, 2014) juge la littérature « à ses débuts » et estime que des recommandations d'application solides ne sont pas justifiées en l'état.
- **Ce qui tient est local** : les conventions que le produit a installées et que son public reconnaît. Rouge pour une erreur, vert pour un succès : un accord, pas une vérité.
- « Cette couleur inspire confiance » est une opinion ; « c'est la couleur que ces utilisateurs associent à l'action principale » se vérifie auprès d'eux.
- La règle de la diapositive précédente ne bouge pas : une couleur ne porte jamais seule une information.

---

## I. La police : une famille, deux ou trois graisses

- **Une famille** pour toute l'interface, deux au maximum (titres, texte), jamais trois.
- Trois critères de choix : les **graisses** disponibles, la **lisibilité en petit corps**, la **licence**.
- Une police n'est pas libre parce qu'elle s'affiche dans un navigateur : la plupart s'achètent, et certaines licences interdisent l'usage web.
- **Deux graisses** suffisent presque toujours : une normale, une plus forte.
- Une troisième graisse employée une seule fois n'est pas une hiérarchie, c'est une exception.

---

## J. L'échelle, et le repli qui sauve la page

- **Trois tailles** sur un écran, produites par un rapport - 1,125, 1,25 ou 1,333 - et non choisies une par une.
- Bootstrap fait autrement : 2,5 / 2 / 1,75 / 1,5 / 1,25 / 1 rem. Ce qui compte est qu'il y ait une suite.
- Deux réglages suivent toujours : l'**interligne** (1,5 chez Bootstrap) et la **longueur de ligne**, comptée en caractères.
- **Pile de repli** obligatoire, dans l'ordre : `system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`.
- Le rendu ne sera pas identique, et ce n'est pas la question : le texte reste lisible et la page ne s'effondre pas.

---

## K. Les espacements et la grille

- **Espacement par pas** : une suite finie, 0 / 4 / 8 / 16 / 24 / 48 px chez Bootstrap 5.3.8, et rien hors échelle.
- Le pas doit être **unique** : « 13 px ici, 21 plus bas » est exactement ce qu'une échelle interdit.
- **Grille de composition** : 12 colonnes sur un écran large, 8, 4, avec gouttière et marges.
- Convention de métier, pas un standard, et elle ne se voit pas sur le rendu : elle explique les alignements.
- Rien à voir avec la **grille d'audit** du § IV, qui est une liste de contrôle à quatre axes.

---

## L. Ce qu'elle ne dit pas

Une charte respectée ne fait pas un écran juste. Elle ne dit rien de quatre choses qui décident de l'usage :

- **les états** : ce qui s'affiche quand la liste est vide, quand ça charge, quand ça échoue ;
- **l'accessibilité** : un contraste se mesure, une cible se mesure, et une charte contient souvent des couples qui échouent ;
- **les composants** : un bouton n'y existe que comme couleur et typographie, jamais comme comportement ;
- **les données** : ce que l'écran montre quand le prix manque, quand le stock est nul, quand le nom est trop long.

---

## M. Ce que la machine peut en recevoir

On ne colle pas une charte dans un générateur : un PDF, un logo en courbes, des Pantone, des « à utiliser avec sobriété ». Ce qui se transmet, ce sont des **valeurs** :

1. les couleurs, en hexadécimal, chacune avec son rôle : texte, fond, action, alerte ;
2. une échelle d'espacement unique, en pixels ;
3. une échelle typographique : trois tailles suffisent pour un écran ;
4. la liste des composants autorisés ;
5. la liste des interdits, la plus utile des cinq.

---

<!-- _class: section -->

# III. Ce qu'on lui donne

---

## A. Des objets, pas des adjectifs

Un adjectif ne se vérifie pas sur un rendu. Un objet, ou il est là, ou il n'y est pas.

| Ce qu'on donne | Ce que ça décide | Comment ça se vérifie |
|---|---|---|
| la spec, collée telle quelle (chapitre 02) | ce qui est à l'écran, dans quel ordre | chaque ligne affichée a un propriétaire |
| les huit contraintes de la fiche, § V | ce qui est interdit | une ligne de contrainte, un verdict |
| `DESIGN.md` | la façon dont c'est fait | ce que le fichier CSS contient |
| le croquis : ASCII dans la spec, ou feutre | l'ordre et le nombre | l'ordre à l'écran est-il le vôtre ? |
| une référence de style nommée et datée | le goût, sans laisser la machine choisir une mode | ce qui y ressemble, ce qui s'en écarte |

La spec est écrite : on ne la réécrit pas pour l'occasion, **on la colle**.

---

## B. DESIGN.md, le contrat de style

- Des règles **dures**, versionnées à côté de la spec, relues **avant chaque demande**.
- Les interdits viennent de la fiche *Panier Local*, § V, en lignes lisibles par l'outil.

```markdown
# DESIGN.md - Panier Local, écran recherche / resultats / panier
# Relu le 23/11/2026 avant la generation. Reference : page catalogue d'une
# epicerie en ligne, capture du 23/11/2026.

Couleurs : une seule couleur d'accent, deux neutres pour le texte, une pour
  les etats signaletiques. Pas de degrade, pas de troisieme accent.
Composants autorises : champ de recherche, liste de resultats, filtre par
  categorie, panier, message d'etat.
Interdits : note en etoiles, badge de promotion, photo produit, jauge de
  stock, avis, avatar, champ code promo, tout ce qui suppose un compte.
```

*Exemple de fabrication.* Ce qui compte est la forme du fichier : des règles qui se vérifient.

---

## C. Trois formulations, trois écrans

| La demande | Ce qui sort le plus souvent | Décisions qui vous appartiennent |
|---|---|---|
| « Fais une belle page pour vendre des produits locaux. » | place de marché générique : photos, étoiles, promotion, compte | aucune : tout ce que la fiche interdit s'y trouve |
| « Voici la spec : recherche, résultats, panier, voilà les champs. » | votre ordre et vos champs, plus ses hypothèses sur visuels, notes, états | celles que la spec nomme explicitement |
| « La spec, `DESIGN.md`, les huit contraintes, et rien qui ne soit pas là. » | votre ordre, vos champs, et **tout ce qui dépasse est signalable** | ce que vous avez écrit, plus une liste courte à retirer |

La troisième n'est pas plus longue à écrire : elle rend chaque élément **accusable**.

---

## D. Ce que la meilleure demande fabrique le moins bien

- **Les quatre états** : ils viennent rarement d'une demande mieux tournante — chapitre 04.
- **La finition** : ce qu'elle fabrique le mieux ; un appât, jamais un sujet de remarque.
- **Le comportement** : des liens marchent **dans l'outil** — chapitre 05 pour le code.
- **La largeur réelle** : le responsive est réglé à l'œil sur la capture, rarement sur vos données.

---

<!-- _class: section -->

# IV. Ce qui en sort

---

## A. La grille, en quatre axes

| Axe | La question |
|---|---|
| **Composants** | un morceau par rôle, nommé avec le mot du métier — ou le même bloc copié trois fois ? |
| **Données** | chaque valeur vient-elle d'un état ou d'un appel, ou est-elle écrite en dur ? |
| **États** | vide, chargement, erreur, cas limites : écrits quelque part, obtenus à l'écran ? |
| **Accès** | les six points mesurables sont-ils tenus dans le code, ou seulement dessinés ? |

- Les deux derniers axes restent **vides à dessein** : une case vide est une information.
- La grille rédigée se remplit en quelques minutes : annexe A, § IV.

---

## B. Ce qui manque, et ce qui arrive à la place

Ce qui manque n'est pas un hasard : c'est ce que la machine a peu vu (chapitre 01, II).

| Contrainte de la fiche | Ce que la machine adore reposer |
|---|---|
| rien en stock, seulement une période de vente | « En stock », une jauge, un compte à rebours |
| pas de compte, pas de visiteur reconnaissable | « Votre panier reprenait », un avatar |
| rien ne note, ne promeut, ne classe | étoiles, « Les plus populaires » |
| aucune image n'est fournie | vignettes produits, visuel décoratif |

*Deuxième colonne : exemples de fabrication, pas des constats sur votre écran.*

---

<!-- _class: statement -->

> **Le nombre d'éléments à l'écran que votre spec ne nomme pas est le nombre de décisions prises sans vous.**

---

## C. Le piège de la finition, en version auteur

- Vous discutez de la couleur avant d'avoir compté ce qui manque.
- Vous avez déjà dit « on nettoiera après » — l'adverbe le plus coûteux du métier.
- Vous songez à le montrer : la fiche exige un écran **présentable**, autre chose.
- Défense 1 : relire l'écran contre la spec, jamais contre le rendu.
- Défense 2 : dire à voix haute ce que l'écran **n'est pas encore** (chapitre 02, II.A).

---

## D. Un outil en bêta, des libellés qui bougent

- L'outil est **déclaré en bêta** ; ses libellés bougent plus vite qu'un support écrit.
- Un export non daté ne se discute plus : datez fichier, commit, déclaration.
- Un libellé introuvable n'est pas une panne : cherchez la **fonction**, pas le mot.
- Les sorties restent chez vous, dans le dépôt — chapitre 06, IV et V.

---

## E. Ce que l'archive contient vraiment

- Par écran : du HTML, ses classes Tailwind, une capture, le tout dans un `.zip`.
- Tailwind : une bibliothèque de classes utilitaires CSS, écrites dans le HTML.
- C'est complet **pour l'outil**, pas pour le projet.

| Ce qui survit sans vous | Ce que vous devez redemander |
|---|---|
| la structure HTML de l'écran plein | les états de l'écran |
| les valeurs de style, écrites en dur | les données réelles de la fiche |
| la capture de démonstration | le clavier, les titres, le contraste |
| | ce que le dossier ne déclare pas |

Ouvrez l'archive **ailleurs que dans les téléchargements** ; si ce qu'elle déclare refuse de s'installer, ouvrez le fichier d'entrée directement (annexe A, II.C).

---

## F. La sortie se sépare en deux

<div class="split">
<div class="split-media"><img src="assets/sortie-outil-deux-branches.svg" alt="Schéma : la sortie de l'outil se divise en deux branches. La branche du haut, « Ce qui survit sans vous », mène à trois éléments : la structure HTML de l'écran plein, les valeurs de style écrites en dur, la capture de démonstration. La branche du bas, « Ce que vous devez redemander », mène à quatre éléments : les états de l'écran, les données réelles de la fiche, le clavier, les titres et le contraste, ce que le dossier ne déclare pas."></div>

Ce que l'archive ne contient pas : rien qui serve de vraies données, rien qui survive à un rafraîchissement, rien qui refuse une saisie fausse, et aucun serveur. Les liens entre écrans qui marchent dans l'outil ne sont pas encore du code de navigation.
</div>

---

## G. Ce que la sortie dit de votre spec

Chaque élément inventé désigne **un trou de votre spec** : pas une faute, une décision que personne n'a prise.

| Ce que la sortie invente | Le trou qu'elle montre |
|---|---|
| des visuels que personne n'a fournis | rien n'était dit sans image |
| un ordre dans la liste des résultats | l'ordre des informations restait ouvert |
| des quantités, un total | aucun montant rattaché à une unité de vente |
| un message après la validation | la spec s'arrêtait au bouton |

Écrivez cette liste de trous **maintenant, à chaud** : les deux chapitres suivants la consommeront.

---

<!-- _class: section -->

# V. Itérer avec des preuves

---

<!-- _class: statement -->

> **Une relance, une chose à vérifier.**

---

## A. Anatomie d'une relance

- **Ce qui ne va pas, localisé** : « la ligne "Noix fraîches décortiquées" affiche un prix ».
- **Ce qui est attendu**, écrit comme vous l'auriez fait : « le catalogue n'en a pas ».
- **Le périmètre figé** : « ne modifie ni la mise en page, ni les autres lignes, ni les textes ».
- **Ce que je regarderai après** : « le rendu de la liste, à la largeur de ma spec ».

Le quatrième point est celui qu'on saute : c'est le seul qui distingue une relance d'une envie.

**Aucun capteur n'est encore branché** : la relance sort de votre fiche, pas d'un rapport d'audit.

---

## B. La fiche de contrôle : cinq colonnes

Un fichier, à côté de la spec — une ligne par chose que vous voulez voir changer.

| Ce qui doit changer | Ce que je regarde pour le savoir | Attendu | Obtenu | Verdict |
|---|---|---|---|---|
| la ligne sans prix affiche un prix | rendu de la liste, à la largeur de ma spec | aucun prix sur cette ligne | | |
| des étoiles de note apparaissent dans les résultats | la même liste | aucune note nulle part | | |
| les résultats s'obtiennent au clavier | tabuler une fois, sans souris | recherche, résultat, panier atteignables | | |

---

## C. Trois règles d'écriture, une relance à la fois

- **Une ligne, une chose** : deux choses, et un échec ne se lit plus.
- **Ce que vous ne pouvez pas regarder n'est pas une ligne** : « plus clair » ne se remplit pas.
- **On vérifie le rendu, pas la réponse** : la machine annonce ce qu'elle n'a pas fait.
- **Une, et consignée** : l'atelier en joue une seule, celle qui vise la ligne la plus mal tenue. Au-delà de trois, on explore, et une exploration sans fiche ne laisse rien.

---

## D. Une ligne, une chose

<div class="split">
<div class="split-media"><img src="assets/une-ligne-une-chose.svg" alt="Deux rangées sur trois colonnes : la relance, le rendu, le Verdict. En haut, trois étiquettes de relance — retirer le prix de Noix fraîches décortiquées, retirer les étoiles, résultats atteignables au clavier — convergent en un seul point, un seul rendu, et une cellule Verdict encadrée de rouge marquée d'un point d'interrogation. En bas, une seule étiquette, une flèche, un rendu, et une cellule Verdict lisible portant « non pris »."></div>

Laquelle des trois n'a pas pris ? Une relance qui porte trois choses ne se relit plus : le verdict porte sur les trois à la fois. Une chose par ligne, et « non pris » veut dire quelque chose.
</div>

---

## E. L'annonce ne remplit pas la colonne

<div class="split">
<div class="split-media"><img src="assets/corrige-contre-prix-affiche.svg" alt="À gauche, une bulle sans cadre d'outil ni marque portant « C'est corrigé ! », qu'une croix rouge empêche de descendre vers la cellule Obtenu ; à droite, le rendu après la relance : la ligne de catalogue « Noix fraîches décortiquées » suivie d'un montant cerclé de rouge pointillé ; une flèche pleine part du rendu et entre dans la cellule Obtenu, qui porte « prix toujours présent »."></div>

Ce qui décide n'est pas ce que la machine écrit sur ce qu'elle a fait, c'est l'écran après la relance (chapitre 04, V.E). La colonne *Obtenu* ne se remplit pas avec la réponse.
</div>

---

## F. Une capture prouve, ou elle décore

- **Quelle affirmation** : « après la relance 1, la ligne sans prix n'affiche aucun prix ».
- **Quel état** elle montre : l'écran plein ne dit rien de l'écran vide.
- **À quelle date, avec quel outil** : le nom du fichier répond à cette question.

```text
AAAAMMJJ-HHMM-relance-01-largeur-etroite.png   prouve
Capture 2026-11-23 114722.png                  décore
```

**Une capture ne prouve que ce qu'elle nomme.** Rangée dans le dépôt, pas dans une messagerie.

---

<!-- _class: exercise -->

## EX-03 - Écrire la charte, générer, vérifier, relancer (25 min, individuel, débrief 5 min)

Un seul écran : celui de *Panier Local*. La spec dit **ce qui est à l'écran** ; la charte dit **comment c'est fait**. Personne ne l'a encore écrite.

- **10 min - écrire la charte** : cinq listes de valeurs, `specs/DESIGN.md`.
- **6 min - reprendre le prompt d'EX-02 et générer** : les trois blocs, la charte entière, Stitch.
- **5 min - vérifier les divergences et leur type** : tenu, approché, ignoré.
- **4 min - compléter le prompt et relancer** : la ligne manquante va à la spec ou à la charte.
- **5 min - débrief** avec le voisin d'à côté, puis la trace.

---

<!-- _class: exercise -->

## EX-03 - Une charte, c'est cinq listes de valeurs

- **Couleurs**, en hexadécimal, chacune avec son rôle : texte, fond, action, alerte.
- **Espacements** : une seule échelle, en pixels - 4, 8, 16, 24 - et aucune valeur hors de l'échelle.
- **Typographie** : une famille, et trois tailles suffisent pour un écran.
- **Composants autorisés** : la liste fermée de ce qui a le droit d'exister.
- **Interdits** : la plus utile des cinq - note, promotion, photo, stock, avis, tout ce qui suppose un compte.
- **Aucun adjectif** : « sobre » ne s'exécute pas ; `#1f7a3d` et `16 px`, si.

---

<!-- _class: exercise -->

## EX-03 - Ce qu'on colle, et dans quel ordre

```text
1. la demande d'EX-02, en trois blocs   chapitre 02, telle quelle
2. votre charte, entière                specs/DESIGN.md
3. une seule phrase
```

- La phrase : « Génère l'écran décrit par ces blocs. Applique la charte à la lettre : couleurs, tailles, espacements, composants autorisés, rien d'autre. »
- On ne réécrit pas la demande d'EX-02 pour l'occasion : c'est la comparaison qui vaut.
- La charte se colle **entière** : la trier, c'est laisser la machine choisir ce qu'elle garde.

---

<!-- _class: exercise -->

## EX-03 - La ligne qu'on ajoute, en quatre morceaux

- **Le verbe** : retire, remplace, affiche, ajoute. Un seul, à l'impératif.
- **L'objet nommé** : « la carte produit », pas « le bloc du haut ». Ce qui n'a pas de nom ne se corrige pas.
- **Le périmètre figé** : « ne change rien d'autre : ni la mise en page, ni les couleurs, ni l'ordre des blocs ».
- **L'observable** : « ensuite je vérifie que... », et une chose qu'on regarde sans interpréter.
- **Aucun adjectif** : plus aéré, plus moderne, plus propre, plus épuré. Un adjectif est un souhait, pas une consigne.
- **Une seule chose par relance** : trois demandes dans une phrase, et vous ne saurez jamais laquelle a marché.

---

<!-- _class: exercise -->

## EX-03 - Trois types de divergence, trois endroits où corriger

- **Contenu manquant** : la spec ne le dit pas. La ligne va dans la spec.
- **Style non tenu** : la charte le dit, l'écran l'ignore. La ligne va dans la charte, en valeur.
- **Invention** : personne ne l'a demandé. L'interdit entre dans la charte, et la relance le retire.
- **Une seule chose ajoutée** avant de relancer : deux, et la comparaison ne dit plus laquelle a pris.
- **Deux captures datées**, `-divergences-v1` puis `-v2` : la comparaison porte sur les deux sorties, pas sur le souvenir.

---

<!-- _class: exercise -->

## EX-03 - Repli, rendu, dossier

**Poste bloqué à l'étape 2 ?** Les trois écrans de `assets/ateliers/pack-ecrans/` remplacent la génération : vous confrontez le premier à votre charte, vous complétez le prompt, et le troisième montre ce que deux passes changent. Vous prenez sinon la sortie du voisin d'à côté, et vous faites tout le reste dessus.

**Rendu en fin d'atelier :** `specs/DESIGN.md`, le prompt en deux versions, les deux captures datées, le tableau des divergences, la ligne « reste à redemander ».

*Dossier de l'atelier : la spec du chapitre 02, la fiche Panier Local (§ V), le dépôt.*

---

<!-- _class: correction -->

## EX-03 - Correction

**Éléments attendus**

- Une charte de **cinq listes**, sans un adjectif : chaque ligne porte une valeur qui se mesure.
- Un prompt **v1** = les trois blocs d'EX-02, la charte entière, la phrase ; un **v2** = le v1 plus une ligne.
- La ligne ajoutée est **du bon côté** : spec pour le contenu, charte pour le style.
- Une ligne par décision, avec verdict **et** type de divergence ; un « approché » est chiffré.
- Deux captures datées, et une comparaison qui dit ce qui a bougé.

**Erreurs fréquentes**

- Une charte d'intentions : la machine la remplit avec ses valeurs.
- Recopier les valeurs de l'exemple du chapitre au lieu de trancher les siennes.
- Relancer sans avoir complété le prompt : la sortie ne peut pas changer.
- Un verdict « à peu près », ou trois lignes ajoutées d'un coup.

**Ce qui manque à l'écran manque au prompt : le style renvoie à la charte, le contenu à la spec.**

---


<!-- _class: statement -->

> **À la reprise, rien de nouveau n'est apporté.**

---

## G. La reprise

- Ce qui n'est pas bouclé se débriefe avec la salle.
- Les points qui ont bloqué se rejouent en binômes, à deux sur le même écran.
- Ce que la marge n'a pas absorbé se traite ici.
- Aucune matière nouvelle : l'après-midi repart de ce qui tient déjà.

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, une seule diapo.
     Consigne de Robin du 03/12 01:39. -->

## Ce que vous gardez - la génération

- Un service en ligne qui produit votre travail **se vérifie la veille** : le compte du jour, ce
qu'il autorise, la politique de données lue et datée.
- **Une barrière payante se remplace, elle ne se contourne pas.**
- On donne des **objets, pas des adjectifs** : la spec collée, le fichier de style, les contraintes
de la fiche. Ce que vous ne nommez pas est décidé à votre place.
- La **charte** fixe des valeurs vérifiables, l'**identité visuelle** est la matière (logo, couleurs,
typographies), le **design system** applique les deux ; le thème que l'outil applique déjà n'est pas
une charte.
- Relecture en **quatre axes** : composants, données, états, accès. Le vide des deux derniers est
une information, pas un oubli.
- **Une relance, une chose à vérifier.** Une capture prouve ce qu'elle nomme, **ou elle décore**.
Ce qui décide est le rendu après la relance, jamais la réponse de la machine.

---

<!-- _class: lead -->

# 04 - Les états et l'accès

## Vide · Chargement · Erreur · Cas limites

**Les quatre écrans que personne n'a dessinés**

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Un écran n'est pas un écran, c'est quatre
- II. Pourquoi la machine ne génère que l'état par défaut
- III. L'accessibilité n'est pas une opinion
- IV. Le premier audit, et ses angles morts
- V. La relance change le résultat
- VI. L'atelier — deux passes sur l'écran d'un autre

---

<!-- _class: statement -->

# « Personne n'a dessiné ces quatre écrans-là. »

Ce sera à vous de les demander.

---

## Le bouton n'a pas répondu

- Vous cliquez sur « Payer ». Pendant trois secondes, rien ne bouge.
- **À main levée** : vous recliquez, vous attendez, vous rechargez, ou vous abandonnez ?
- Aucune de ces quatre réactions n'est absurde : c'est l'écran qui n'a pas dit qu'il avait reçu le clic.
- Un écran, ce n'est pas un écran : c'est quatre situations, et celle que vous voyez n'est jamais celle des autres.
- Qui a déjà vu un écran vide sans une seule phrase pour en sortir ?

---

<!-- _class: section -->

# I. Un écran n'est pas un écran, c'est quatre

---

## A. Les quatre écrans, dessinés

<div class="flex justify-center"><img src="assets/ecran-quatre-etats.svg" alt="Le même écran de panier dessiné quatre fois : vide avec une issue, chargement en squelette de formes grises avec bouton neutralisé, erreur avec un champ signalé et une seule action, et les données réelles qui débordent"></div>

---

## B. Le même écran, quatre problèmes

Le dossier d'export que vous avez en main contient **un** écran.

| État | Ce qui se passe | Ce que l'écran doit dire | Ce qu'il faut prévoir |
|---|---|---|---|
| **Vide** | rien à afficher, encore ou plus | pourquoi il n'y a rien, et par où commencer | une action qui remplit l'écran |
| **Chargement** | l'information n'est pas arrivée | que quelque chose est en cours | l'action neutralisée le temps de la réponse |
| **Erreur** | le serveur a refusé, la saisie n'est pas valable | ce qui a échoué, si c'est rattrapable | réessayer, ou revenir au champ fautif |
| **Cas limites** | la donnée n'a pas la forme de la maquette | rien de spécial — mais tout doit tenir | l'écran reste utilisable |

Quatre questions différentes : quatre contenus, quatre sorties, quatre tonalités.

---

## C. L'état vide — un fait, une explication, une sortie

```html
<!-- ce que la machine produit si on ne lui demande que « l'écran de mes commandes » -->
<section class="empty">
  <h3>Aucune commande</h3>
</section>

<!-- ce qu'on obtient en exigeant un état vide -->
<section class="empty">
  <h3>Aucune commande pour le moment</h3>
  <p>Une commande apparaît ici dès que le producteur l'a confirmée.</p>
  <a href="/catalogue">Parcourir le catalogue</a>
</section>
```

Le premier bloc n'est pas une faute de goût : c'est une information manquante.

**Vide ≠ zéro résultat.** Le compte nouveau-né s'invite au catalogue ; la recherche sans résultat s'invite à élargir. Le même écran vide pour les deux laisse l'un sans issue.

---

## D. L'état de chargement — rassurer, et ne pas laisser cliquer deux fois

- **Dire ce qui est en cours** : un squelette vaut mieux qu'un rotor sans contexte
- **Neutraliser l'action** le temps de la réponse
- Un « Valider » resté cliquable pendant l'envoi produit deux commandes
- **Prévoir le cas où ça traîne** : une échappatoire au-delà de quelques secondes
- **Panier Local** (Awa) : dire si l'écran attend encore ou s'il a perdu

Un écran qui attend sans rien dire est un écran que l'on quitte. C'est un défaut d'interface, pas un défaut réseau.

---

## E. L'état d'erreur — trois informations, une action

1. **Ce qui a échoué**, dans les mots de l'utilisateur : « Votre adresse de livraison n'a pas pu être enregistrée », pas `HTTP 500`
2. **Si c'est rattrapable par lui**, et comment : le champ en cause est signalé, sans tout ressaisir
3. **Une seule action principale** : réessayer, ou corriger

« Une erreur est survenue » n'est pas un message d'erreur : c'est un constat sans suite. Deux actions principales concurrentes, c'est un écran où l'on reste.

**Erreur ≠ vide.** Une panne affichée comme un écran vide envoie l'utilisateur se croire seul en cause.

---

## F. Les cas limites — quand la donnée réelle arrive

- un libellé beaucoup plus long que celui de la maquette
- un montant plus long que sa colonne, ou avec des décimales
- une image absente ou ratée
- zéro résultat, un seul résultat, une liste qui défile
- un texte de confirmation dans une langue plus longue que le français

**À tester sur les données de Panier Local** : « Confiture extra de châtaigne et vanille Bourbon de Madagascar, pot familial à partager » — plus du triple du nom le plus court ; deux « Œufs plein air, douzaine » à deux prix ; une ligne sans prix ; aucune photo fournie.

Ce n'est pas une finition, c'est une donnée de conception. Un écran qui casse avec les données réelles n'a jamais été vérifié : il a été regardé.

---

## G. La ligne de panier face à la donnée réelle

<div class="flex justify-center"><img src="assets/ligne-panier-donnee-reelle.svg" alt="À gauche la ligne de panier de la maquette : photo, nom court, producteur et prix à sa place ; à droite quatre lignes du catalogue réel sans photo : un nom qui tourne sur quatre lignes avec son prix qui déborde de la colonne, deux lignes au nom identique chez deux producteurs à deux prix, et une ligne dont la colonne de prix reste vide"></div>

---

## H. Voyez-le comme une machine à états

Vous codez des machines à états toute la journée : un écran d'application en est une.

<div class="media-reduit"><img src="assets/machine-etats-etat-panier.svg" alt="Graphe de quatre états — Chargement, Contenu, Vide, Erreur — reliés par six transitions étiquetées : données reçues, nouveau filtre, aucun résultat, nouvelle demande, refus du serveur, réessayer"></div>

Le blanc de la maquette est simplement une transition non décrite. Écrivez la condition de fini dans la spec :

> L'écran est fini quand ses quatre états existent, que chacun propose une sortie, et que la donnée la plus laide qu'il puisse recevoir y tient.

Cette phrase se vérifie. C'est ce qui la distingue de « l'écran est beau ».

---

## I. Ce que la forme promet, ce que l'écran répond

- **Affordance** (Norman, 1988) : ce que la forme promet comme geste, avant tout texte.
- Le test : montrez l'écran sans mode d'emploi, regardez ce que la personne essaie de toucher.
- Trois ruptures générées : le bloc qui a l'air d'un bouton sans en être un, l'élément inactif qui garde l'air actif, la phrase là où un verbe suffit.
- **Feedback** : ce que l'écran dit après le geste - reçu, en cours, terminé ou échoué.
- Ce n'est pas une animation, c'est une information : un bouton immobile fait cliquer deux fois.
- L'affordance est une promesse, le feedback la tient.

---
<!-- _class: section -->

# II. Pourquoi la machine ne génère que l'état par défaut

---


## A. Le cas favorable est le plus représenté

- Entraînée sur des écrans publiés : accueils, démos, captures marketing, composants en vitrine
- Sur ces écrans, **il y a toujours des données**
- Les états vide, de chargement et d'erreur ne se photographient pas : rarement publiés, rarement vus
- Elle n'oublie rien : elle **reproduit une fréquence**, celle du cas favorable
- Ses douze produits inventés complètent vos hypothèses par les siennes

Et la finition rend le blanc invisible : on ne conteste pas volontiers ce qui est bien présenté.

---

## B. Trois formulations, trois résultats

| Ce que vous demandez | Ce que vous obtenez | Ce qui manque |
|---|---|---|
| « L'écran de mes commandes » | le cas favorable, joliment rempli | les trois autres états |
| « … avec un état vide et un état d'erreur » | deux blocs gris, un texte générique | le contenu, l'action de sortie, le cas où ça traîne |
| « … et pour chaque état, le texte exact, l'action de sortie, et ce qui est neutralisé pendant l'attente » | un écran décliné, discutable mais complet | rien d'automatique : c'est à vous de juger le texte |

La troisième ligne ne coûte pas plus de mots que la première. Elle déplace la décision.

---

<!-- _class: section -->

# III. L'accessibilité n'est pas une opinion

---

## A. Deux référentiels nommés, avec leur version

- **RGAA 4.1.2** — le référentiel opposable en France : arrêté du 18 décembre 2024, 106 critères, 258 tests
- Adossé au **WCAG 2.1, niveaux A et AA** : c'est la base d'un audit légal dans notre contexte
- **WCAG 2.2** — le référentiel international, la référence la plus courante des outils d'audit
- **RGAA v5 en rédaction**, annoncée fin 2026 : on reste à la 4.1.2, on la date

On nomme le référentiel *avec sa version*, jamais « les règles d'accessibilité » : la taille minimale d'une cible tactile n'existe pas dans WCAG 2.1, elle est apparue avec la 2.2.

---

## B. Six points qui se vérifient

| Point | Ce qui doit être vrai | Le geste qui vérifie |
|---|---|---|
| **Nom accessible** | un nom annoncé, autre que son exemple | inspecter : un `<label>` associé ou un `aria-label` explicite |
| **Focus visible** | on voit à tout moment où l'on est au clavier | tabuler sans souris sur toute la page |
| **Ordre de tabulation** | ordre logique, et l'on sort des boîtes ouvertes | tabuler jusqu'au bout, une seule fois |
| **Contraste** | **4,5:1** en texte courant, **3:1** en gros texte (WCAG 2.2, critère 1.4.3) | lire le ratio mesuré et le ratio attendu du rapport |
| **Taille de cible** | **24×24 pixels CSS minimum** (WCAG 2.2, critère 2.5.8, niveau AA) | lire la taille rendue dans les outils de développement |
| **Hiérarchie des titres** | un seul niveau 1, aucun niveau sauté, de vrais titres | lister les titres de la page dans l'inspecteur |

Chaque ligne : une exigence écrite, un geste qui la mesure, un verdict. Aucun avis à recueillir.

---

## C. Ce que l'export produit souvent

- le `placeholder` pris pour étiquette — il disparaît dès la saisie
- `outline: none` dans le CSS exporté, par esthétique : le focus devient invisible
- ordre du code ≠ ordre visuel ; une boîte modale qui retient le clavier
- texte gris clair sur fond très clair, hérité du thème
- icône dessinée sans aire de clic élargie
- titre « visuel » en paragraphe gras ; saut du niveau 1 au niveau 4

Six défauts, six verdicts mesurables — et non six discussions de goût.

---

## D. Ces six points, ce sont les trois personnes de Panier Local

| Qui | Sa contrainte | Ce qu'elle rend vérifiable |
|---|---|---|
| **Nadia** | lit à l'agrandissement, se déplace au clavier | focus visible, ordre de tabulation, texte agrandi resté entier |
| **Youssef** | tablette posée au comptoir, gants aux mains, aucun pointeur | cible 24×24, aucune action au survol ni au geste maintenu |
| **Awa** | réseau par coupures, jusqu'à la remorque | l'écran dit s'il attend ou s'il a perdu ; réessayer ne ressaisit rien |

Aucune des trois ne réclame une opinion : chacune se vérifie sur le rendu.

---

## E. Ce que le clavier voit, ce que le lecteur annonce

- **Le test du clavier, sans souris** : atteignable, visible, dans l'ordre de lecture, refermable
- Le lecteur d'écran annonce **le nom, le rôle et l'état** de ce qui reçoit le focus
- Sans nom accessible : « champ de saisie » ; un bouton `<div>` reste du texte
- Un bon `aria-label` peut être un mauvais mot : « Sélectionnez une option » sur un champ de quantité

Techniquement conforme et parfaitement inutilisable : aucun outil automatique ne le verra. Mais vous pouvez l'entendre.

---

## F. Deux écritures du même bouton

```html
<!-- passe le contrôle de style, rate l'utilisateur -->
<div class="btn" onclick="valider()">Valider</div>
<input placeholder="Quantité">

<!-- ce que vous exigez -->
<button type="submit">Valider</button>
<label for="quantite">Quantité</label>
<input type="number" id="quantite" name="quantite" min="1" value="1">
```

La seconde coûte deux lignes : atteignable au clavier, annoncée par un lecteur d'écran, acceptée par l'audit. Vos yeux de développeurs y suffisent.

---
<!-- _class: section -->

# IV. Le premier audit, et ses angles morts

---


## A. Lancer l'audit, lire les items — pas la note

- **Lighthouse** : l'audit d'accessibilité de Chrome et Edge, aucune installation
- Ouvrir le rendu, lancer l'audit, **lire les items un par un**
- Une note globale flatteuse pendant que trois items restent ouverts ne dit rien ; la liste des items, si
- Les items qui remontent sont ceux de tout à l'heure : contrastes, noms, `alt`, titres, cibles, focus

Ce sont des violations **objectives, localisées, corrigeables une par une**. C'est ce qui rend la relance possible.

---

## B. Ce qu'un audit ne trouvera jamais

**Les outils automatiques laissent passer environ 30 % des barrières d'accessibilité** — donnée du Government Digital Service, reprise dans la documentation de l'outil de test `jest-axe`.

| Ce que l'audit ne juge pas | Pourquoi il passe à côté |
|---|---|
| un message d'erreur muet | le texte est bien contrasté, bien balisé, correctement annoncé |
| un ordre de tabulation illogique | l'ordre est valide ; seul un humain sait ce qui devrait venir après |
| un texte alternatif présent et faux (`alt="image"`) | l'attribut existe, le contrôle est satisfait |
| un état vide sans sortie | l'audit ne connaît que ce qui est affiché |
| **tout écran que vous n'affichez pas** | il audite le document courant, dans l'état courant |

Un rapport vert n'est pas un écran accessible : c'est un rapport vert. D'où quatre audits, un par état.

---

<!-- Repère formateur : reprise d'`ecran-quatre-etats.svg` (§ X, reprise choisie à « Ce qu'un audit ne trouvera jamais » plutôt qu'à la clôture du ch. 06). On re-projette la même figure, un audit par état affiché. -->

## C. Quatre audits, un par état

<div class="flex justify-center"><img src="assets/ecran-quatre-etats.svg" alt="Le même écran de panier dessiné quatre fois : vide avec une issue, chargement en squelette de formes grises avec bouton neutralisé, erreur avec un champ signalé et une seule action, et les données réelles qui débordent"></div>

---

<!-- _class: section -->

# V. La relance change le résultat

---

## A. Ce que dit l'étude, et ce qu'on en garde

Doush et Kassem (2025), *Universal Access in the Information Society*, vol. 24, p. 3483-3506 : **quatre modèles**, **onze composants**, évalués au clavier et au lecteur d'écran.

- Le code produit est **sémantiquement valide** : de vraies balises, une structure cohérente
- Il **échoue fréquemment à la conformité complète tant qu'on ne relance pas**
- Les prompts de suivi l'améliorent nettement

Des chiffres, nous n'en gardons que ce qu'ils disent du geste : **les nôtres, vous allez les compter**. Ce que l'étude installe, c'est une asymétrie — une première sortie correcte en apparence, une seconde sortie mesurée.

---

## B. La liste n'est pas une politesse, c'est un capteur

- une **liste numérotée** d'items indépendants : un item = une violation relevée
- pour chaque item, **l'écart mesuré** — ce que l'outil affiche
- et **ce qu'exige le référentiel** : le seuil, le critère
- **la correction attendue**, formulée comme vous l'auriez écrite vous-même
- **le périmètre figé** : « ne modifie rien d'autre »

Sur cette liste, la machine joue sur son terrain : appliquer des correctifs locaux. À « améliore l'accessibilité », elle revient avec sa version préférée de l'écran — celle que lui dicte la fréquence — et vous avez tout à rejuger.

---

## C. Écrire une relance qui porte (1/2)

> **Ce qui ne produit rien —** « Améliore l'accessibilité de cet écran. »
>
> **Ce qui produit un correctif —** « Corrige les six points suivants. Ne modifie ni la mise en page, ni les textes, ni les données.

1. Le champ de quantité n'a pas de nom accessible : ajoute un `<label>` associé, libellé « Quantité » (pas « Sélectionnez une option »).
2. Le texte `#9ca3af` sur fond `#f9fafb` échoue au contraste : il faut 4,5:1 en texte courant (WCAG 2.2, critère 1.4.3).
3. Le bouton de suppression n'a pas de cible assez grande : 24×24 pixels CSS minimum (WCAG 2.2, critère 2.5.8).

---

## D. Le gris de l'item 2, mesuré

<div class="split">
<div class="split-media"><img src="assets/contraste-mesure.svg" alt="Trois panneaux alignés : un aplat gris légendé « le texte » et la valeur #9ca3af, un aplat très clair légendé « le fond » et la valeur #f9fafb, puis le même couple rendu, le texte « #9ca3af sur #f9fafb » écrit en gris sur fond très clair. Au-dessous, la mesure : ratio des deux valeurs 2,43:1, exigé en texte courant 4,5:1, verdict échoue, et la mention que la mesure porte sur les deux valeurs et non sur ce tirage."></div>

Le couple sort de l'écran, pas d'une palette : c'est l'item 2 de la relance.

Le ratio ne se juge pas à l'œil sur la projection. Il se calcule sur les deux valeurs, et le référentiel est nommé.

Un gris « à peu près » échoue : c'est un item de plus dans la liste, pas une nuance à discuter.
</div>

---

## E. Écrire une relance qui porte (2/2)

4. Le focus est invisible sur les liens : retire `outline: none` et remplace-le par un style de focus visible contrasté.
5. Le titre de section est un paragraphe en gras : remplace-le par un titre de niveau 2, sans sauter de niveau.
6. Une image de producteur est sans texte alternatif : décris ce qu'elle montre, ou décris son rôle. »

Six items, six verdicts. Après la sortie, vous ne demandez pas « as-tu tout corrigé ? » : **vous relancez l'audit**. C'est la seconde passe, et c'est elle qui décide.

---

## F. Mesurer l'écart — le tableau que vous remplirez

| | Passe 1, sans capteur | Passe 2, avec capteur | Après la relance |
|---|---|---|---|
| Violations relevées par l'audit | — | | |
| Défauts relevés à la main seulement | | | |
| Violations restées après correction | — | — | |

Personne ne peut le préremplir à votre place, et c'est très exactement la leçon.

**Ce que la relance ne garantit pas :** une sortie valide n'est pas un écran accessible. Second audit, même écran, même état.

---

## G. Les indicateurs de succès, ce que la machine rejoue

Des faits qui doivent être vrais pour que l'écran soit bon, écrits pour qu'un outil les rende vrais ou faux.

- **Écrits avant** la génération : trouvé après, un critère est une justification
- **Exécutables** : une commande, une valeur mesurée, jamais un adjectif
- **Stables** : même mesure, même état de l'écran, même résultat
- **Falsifiables** : un écran réellement mauvais doit y échouer
- La machine rejoue la mesure ; ce qu'un message doit dire reste à votre main

---
<!-- _class: section -->

# VI. L'atelier — deux passes sur l'écran d'un autre

---


<!-- _class: exercise -->

# EX-04 — Auditer en deux passes (45 min, individuel, rendus croisés)

D'abord ce qui manquait à votre écran. L'audit, ensuite, porte sur celui du voisin.

Vous n'auditez pas votre écran : vous auditez **celui du voisin d'à côté**. On juge plus froidement l'écran qu'on n'a pas fait soi-même, et c'est cette froideur que l'audit exige.

1. **10 min — les quatre états, sur votre écran.** Une relance par état manquant (vide, chargement, erreur, cas limites), une chose à la fois, chaque sortie rangée et nommée par son état.
2. **4 min — échange.** Chacun ouvre le rendu du voisin ; on note quelle donnée on a sous les yeux, le rendu n'est peut-être pas l'écran vide.
3. **7 min — passe 1, sans capteur.** À l'œil, au clavier, avec les quatre états autant que possible : vous produisez une liste numérotée de défauts.
4. **7 min — passe 2, avec capteur.** Même écran, audit lancé : vous ajoutez ce qu'elle signale, vous **barrez** ce que vous aviez écrit et qu'elle ne confirme pas, vous **entourez** ce qu'elle ne dit pas.

---

<!-- _class: exercise -->

# EX-04 — Relance, re-mesure, débrief

Même écran, même état — on compare des listes, pas des impressions.

5. **6 min — la relance.** Un item par violation : valeur mesurée, critère, correction attendue, phrase de périmètre figé. Vous la donnez à l'outil qui a produit l'écran, ou à celui que le formateur indique.
6. **3 min — re-mesure.** Nouvel audit sur la nouvelle sortie, même écran, même état ; vous reportez les trois colonnes.
7. **8 min — débrief** commun : qui a trouvé quoi sans le capteur, combien de violations restaient, quelle formulation a le mieux marché.

---

<!-- _class: exercise -->

# EX-04 — Minuteur, livrables, trois interdits

**45 min dont 8 de débrief.** L'audit n'a pas le droit de tourner pendant la passe 1 : c'est elle qui sert de référence.

**Rendu en fin d'atelier :** les quatre sorties d'états (ou les trois lignes qui en tiennent lieu), la liste de la passe 1 ; celle de la passe 2, avec ce qui a été barré et entouré ; la relance **telle qu'elle a été écrite** ; le tableau à trois colonnes.

- **Personne ne corrige le code à la main** : sinon on ne mesure plus la relance
- On n'échange pas un écran déjà corrigé
- On n'audite pas l'état qu'on préfère : un seul état, c'est un blanc, et le blanc est un défaut
- Un item incompréhensible reste dans la liste, marqué comme tel — c'est une information sur l'outil

---

<!-- _class: correction -->

# EX-04 — Ce qui doit apparaître dans vos listes

- La **passe 1** contient des défauts que l'audit ne signalera jamais : message muet, état vide sans sortie, libellé correct mais faux, tabulation illogique
- La **passe 2** ajoute des items mesurés : contrastes, cibles, noms accessibles, hiérarchie de titres
- Elle retire parfois un défaut « d'école » qui était en fait conforme
- La **relance** est une liste numérotée : valeur mesurée, critère nommé, correction attendue, périmètre figé
- La **re-mesure** baisse, et ne descend presque jamais à zéro : le reste est technique et mal formulé, ou hors de portée du capteur

---

<!-- _class: correction -->

# EX-04 — Les six façons de rater l'atelier

- Relance vague (« améliore l'accessibilité ») : la sortie est un nouvel écran, pas une correction, et il faut tout rejuger
- Corriger soi-même dans le code, puis attribuer le progrès à la relance
- Compter la passe 2 sans avoir compté la passe 1 : sans premier chiffre, il n'y a pas de différence, seulement une impression
- Conclure d'un rapport sans item que l'écran est accessible
- Auditer un seul état, puis généraliser à l'écran
- Ajouter « et rends-le plus moderne » : le périmètre n'est plus figé, la sortie est imprévisible

**À retenir : compter, rendre la liste, recompter.**

<!-- 34 diapositives · ~25 min de projection hors atelier (jour 1 : cours 35 min, EX-04 joué 55 min les deux passes, § 4.5 20 min) · exercices projetés : EX-04 (énoncé + consigne, puis 2 corrections) -->

---

## Jour 2 - la reprise

- Les maquettes sont rouvertes : la spec en trois blocs, l'écran généré, son budget de crédits.
- Les quatre états reviennent à l'écran : vide, chargement, erreur, cas limites.
- Les chiffres de l'audit sont rejoués : passe 1, passe 2, après la relance.
- Chacun relève son **quota AI Studio, mode Build**, et le date : le chapitre 05 se joue dessus.
- Un compte bloque ? On travaille sur la sortie d'un voisin, pas sur un second compte.

Aucune matière nouvelle n'est apportée : le jour 2 repart de ce qui tient déjà.

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, une seule diapo.
     Consigne de Robin du 03/12 01:39. -->

## Ce que vous gardez - les quatre états

- **Un écran n'est pas un écran, c'est quatre** : vide, chargement, erreur, cas limites. Chacun a
son contenu, sa sortie, son ton - et le blanc n'est pas un oubli, c'est un défaut.
- L'état par défaut **n'est pas un oubli** : la machine reproduit la fréquence de ce qu'elle a
appris. **Ne pas demander les états, c'est les supprimer.**
- L'accessibilité **se mesure** contre un référentiel nommé et daté : RGAA 4.1.2, WCAG 2.2,
contraste 4,5:1 en texte courant, cible 24 × 24 pixels CSS.
- Un rapport vert **n'est pas un écran accessible** : l'automatique laisse passer environ 30 % des
barrières et n'audite que l'état où on le lance - quatre états, quatre lancers.
- "Je te liste ce qui ne va pas" **est un capteur, pas une politesse** : la relance fait baisser le
chiffre, et c'est le chiffre - pas la promesse de la machine - qui le dit.

---

<!-- _class: lead -->

# 05 - Le prototype qui devient du code

Un écran tout seul ne dit pas s'il est juste : il dit qu'il est joli.

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Un prototype est une hypothèse
- II. Le clic : relier les écrans
- III. Récupérer le dossier, et le relire
- IV. Le handoff n'est pas un envoi
- V. Ce qui survit, ce qui meurt

---

## Ce prototype peut-il encore trancher ?

- Vos trois écrans sont reliés. **À main levée** : que peut encore décider ce prototype ?
- L'utilisateur trouve-t-il le produit ? Le parcours tient-il ? Le code est-il propre ? Le prix est-il juste ?
- Deux de ces quatre questions ne se tranchent plus ici : le code n'existe pas encore, et le prix ne se décide pas dans une maquette.
- Un prototype est une hypothèse : ce qu'il ne peut plus trancher, il faut le dire avant de le montrer.

---
<!-- _class: section -->

## I. Un prototype est une hypothèse

---


## A. Quatre crans, quatre questions

<div class="flex justify-center"><img src="assets/les-quatre-crans.svg" alt="Escalier de quatre marches montantes de gauche à droite, numérotées de 1 à 4. Marche 1 : une maquette — l'idée est-elle juste ? Marche 2 : des écrans reliés — l'ordre tient-il ? Marche 3 : un projet — est-ce un projet, ou une page déguisée ? Marche 4 : une fonctionnalité — ce qu'on a dessiné existe-t-il dans les données ?" style="width:800px"></div>

---

<!-- _class: statement -->

Un prototype n'est pas un livrable en moins bien.

C'est une question posée à un objet.

---

## B. Écrire la question avant de cliquer

- la question que ce cran doit trancher
- ce qui y répondra : ce que vous devrez voir
- ce que vous ne ferez pas avec ce cran
- un prototype ne prouve ni la performance, ni la donnée vraie, ni la maintenance

Ces trois lignes donnent un **critère d'arrêt**. Sans lui on s'arrête quand ça ressemble : c'est une humeur, pas un critère.

---
<!-- _class: section -->

## II. Le clic : relier les écrans

---


## A. Le référentiel a un mot : enchaînement

- le titre adossé : RNCP37873, Concepteur développeur d'applications (CDA)
- pas seulement « réaliser les maquettes » : **modéliser leur enchaînement**
- le premier y ajoute le RGAA, dans les maquettes et leur enchaînement
- le lien entre deux écrans est une matière de travail, comme un écran

---

## B. Relier les trois écrans, dans les deux sens

<div class="flex justify-center"><img src="assets/enchainement-trois-ecrans.svg" alt="Trois écrans neutres étiquetés recherche, résultats, panier, reliés par deux flèches entre chaque paire, une vers la droite et une vers la gauche. Sous le panier, une flèche descend vers un encadré « panier vide : impasse, aucun message ». Au-dessus des écrans, une ligne pointillée part du panier et s'arrête sur une croix avant le premier écran, annotée « rien ne dit où l'on revient »." style="width:800px"></div>

---

## C. Ce que l'enchaînement montre

| L'écran seul laissait croire | L'enchaînement montre |
|---|---|
| l'action principale est évidente | elle est à tant d'écrans de l'intention |
| le bouton « Continuer » fonctionne | vide, il mène à une impasse sans message |
| la page est autonome | quelque chose doit survivre au départ |
| la page se termine proprement | rien ne dit où l'on revient |
| le chargement est un détail | un écran traversé à chaque transition |
| le focus est une affaire de style | il reste où il était, rien n'annonce le déplacement |

Ce n'est pas une liste de défauts : ce sont les **décisions que la maquette a prises pour vous**.

---

## D. Relier sans retravailler

- ne reliez que le **chemin principal** écrit par la spec
- annoncez à l'outil en termes d'écrans, pas d'effets
- repérez l'état de départ de l'écran d'arrivée : vide ou plein
- faites le trajet à l'envers une fois sur deux, et une fois au clavier

---

<!-- _class: section -->

## III. Récupérer le dossier, et le relire

---

## A. Trois façons de récupérer le dossier

| Ce que vous récupérez | Ce que ça ne contient pas | À la réception |
|---|---|---|
| l'archive de l'outil de maquette (Stitch) | serveur, dépendances, liens durables | les liens tiennent-ils hors de l'outil ? |
| l'archive de Google AI Studio, mode Build | vos décisions, vos données, vos clés | ce que le fichier de scripts sait lancer |
| le dépôt Git | ce qui n'a jamais été commité | la branche, le commit, et qui les a écrits |

L'archive est complète **pour elle** : de quoi afficher la page, pas de quoi faire vivre le projet.

---

## B. Le geste, pas le libellé

- le fichier qui déclare dépendances et scripts est ce qui **fait projet**
- lisez-le avant tout le reste : ce qui est requis, ce qui se lance
- décompressez ailleurs que dans le dossier de téléchargement
- installation impossible : ouvrez le fichier d'entrée, mesurez ce qui dépendait du serveur
- une clé n'est pas dans le code : elle reste dans le coffre de l'outil
- ce qui reste disponible se vérifie, ça ne se suppose pas : on note et on date

Relevé du 23/11/2026 : les libellés des menus changent tous les trois mois, on relève le geste, pas le nom du bouton.

---

## C. L'arborescence qui arrive

Archive d'exemple téléchargée un 23/11/2026, commentaires ajoutés pour la lecture.

```
proto-panier/                 ← racine reçue, telle quelle
├── index.html                ← ce que le navigateur charge en premier
├── package.json              ← dépendances + scripts : c'est lui qui dit « projet »
├── metadata.json             ← ce que l'outil gardait pour lui : à garder ou à retirer
├── server/                   ← le petit serveur que l'outil a ajouté
│   └── index.js              ← là où vivent les appels qui ont besoin d'une clé
└── src/
    ├── main.tsx              ← où l'on monte l'application dans la page
    ├── App.tsx               ← l'écran racine : lequel des trois ? les autres sont-ils venus après ?
    └── components/
        ├── ProductList.tsx   ← un écran ? un morceau d'écran ? les deux se ressemblent
        ├── CartPanel.tsx     ← « Cart » ici, « Panier » dans la spec : même objet, deux noms
        └── ui/
            └── Button.tsx    ← le composant que vous allez garder, et nommer vous-même
```

Les noms exacts bougent d'une version à l'autre : les relever est le travail, pas les retenir.

---

## D. Trois questions à poser aux fichiers

| Question | Où on la pose | Ce que ça veut dire sinon |
|---|---|---|
| **quels composants ?** | dossier des composants et écran racine | tout est dans l'écran racine : une page, pas une application |
| **d'où viennent les données ?** | le corps des composants, valeur par valeur | une donnée de démonstration collée dans la page |
| **où sont les états ?** | la même zone, et le rapport du chapitre précédent | les états ont été dessinés, pas écrits |

Elles se posent avec vos outils : recherche dans les fichiers, lecture, exécution.

---

## E. Huit signes à chercher dans le code généré

| Signe dans le fichier | Ce que ça veut dire | Le geste |
|---|---|---|
| une `div` avec un clic, à la place d'un `button` | le clic marche à la souris, plus au clavier | remplacer par l'élément qui porte le rôle |
| une couleur écrite en dur, à un seul endroit | le jeton de style n'a pas survécu au passage | remplacer par le jeton, ou créer le jeton |
| le même composant recopié avec une classe de différence | la machine a mieux ressemblé que réutilisé | extraire, nommer, vérifier les deux usages |
| un nom, un prix, une date figés dans le corps | donnée de démonstration sans permission | la déplacer là où vivent les données |
| `TODO`, « bientôt disponible », un bouton sans effet | fonctionnalité fantaisie | le bouton part, ou la fonction arrive |
| une clé recopiée dans un fichier du client | elle est lisible dans le navigateur de n'importe qui | elle repasse côté serveur, traitée comme compromise |
| aucun état de chargement, aucun traitement d'erreur | l'écran n'existe que dans le monde où tout marche | reporter ici les états du chapitre 04 |
| `Component1`, `NewFile`, `test2` | les noms ne portent aucune information | renommer avec le mot du métier, maintenant |

**Vingt-cinq minutes : les huit signes sont cherchés un par un dans votre dossier, chacun.**

---

<!-- _class: exercise -->

## EX-05 - Trois écrans, un dossier, une relecture

**35 min · individuel · débrief au tableau**

1. reliez trois écrans de *Panier Local* ; trajet dans les deux sens, une fois au clavier
2. téléchargez le dossier, décompressez-le ailleurs, ouvrez-le en local
3. commentez-le ligne à ligne : composants, données, états

Chaque ligne commentée reçoit un marqueur : **à garder**, **à renommer**, **à retirer**.
Livrable déposé avant le débrief : l'arborescence annotée, et une ligne de conclusion par question.

---

<!-- _class: correction -->

## Ce que le débrief attend

- une note **née du trajet**, pas de l'écran : un retour qui n'existe pas
- une arborescence annotée : un rôle ou une question explicite par fichier
- trois conclusions qui citent **des fichiers et des lignes**, pas des impressions
- chargement, vide et erreur cherchés dans le code, ou leur place dite
- l'appel au modèle ne marche pas en local : le coffre est resté chez l'outil
- erreurs classiques : lire le rendu, commenter l'apparence, vouloir tout comprendre

**Ce qui n'a pas été relu n'est pas récupéré, seulement reçu.**

---

<!-- _class: section -->

## IV. Le handoff n'est pas un envoi

---

<!-- _class: statement -->

Le handoff est un instant, la synchro est une pratique.

---

## A. Quatre couches, dont trois ne sont pas dans l'archive

| Couche | Ce qui casse si rien n'est dit | La pratique qui tient |
|---|---|---|
| **jetons de style** | chaque reprise réinvente une valeur | une source unique de valeurs, relue avant chaque génération |
| **noms de composants** | trois noms pour le panier, deux cartes pour un produit | la liste des noms, écrite au moment de la spec |
| **outillage** | chacun redémarre à sa façon | les commandes dans le dépôt, pas dans une conversation |
| **gouvernance** | la machine écrit dans ce qui se publie | une relecture, avant l'endroit qui compte |

---

<!-- _class: lead -->

**Quatre couches se transmettent. La synchro, elle, ne se transmet pas : elle se tient.**

<div class="flex justify-center"><img src="assets/quatre-couches-et-la-synchro.svg" alt="Quatre boîtes alignées de gauche à droite, reliées par trois flèches pleines : 1. Jetons — couleurs, espacements, typographies nommés ; 2. Noms — le mot du métier, un seul par objet ; 3. Outillage — ce qui lance, ce qui contrôle, ce qui formate ; 4. Gouvernance — qui écrit, qui relit, ce que le dépôt accepte. La quatrième boîte est d'un bleu plus soutenu. Une flèche en pointillés couleur brique part du bas de cette quatrième boîte, longe le bas du schéma de droite à gauche, puis remonte entrer dans le bas de la première boîte ; elle est étiquetée « la synchro rouvre le lien »." style="width:1040px"></div>

---

## Trois pratiques, et elles suffisent

- ce que l'outil écrit porte un **signe** qui dit que ce n'est pas vous
- une personne **relit** avant ce qui devient public ou publié, et elle est nommée
- les décisions d'écran vivent dans un **fichier du dépôt**, pas dans la conversation

Un outil qui sait pousser **et** tirer ne donne pas un gain de temps : il donne une responsabilité.

---
<!-- _class: section -->

## V. Ce qui survit, ce qui meurt

---


## A. Un tri, ni une perte ni un gain

| Objet | Survit si | Meurt si |
|---|---|---|
| les jetons de style | vous les nommez une fois, dans un seul fichier | ils ont été écrits en dur, écran par écran |
| les noms de composants | le mot du métier a été écrit avant la génération | la machine a nommé, chacun renomme dans son coin |
| les états | vous les redemandez **en code**, pas en image | vous comptez sur la maquette pour les transmettre |
| l'accessibilité | ce qui a été corrigé avant est reparti dans le dossier | le dossier a été relu sans capteur |
| les données | elles viennent d'un état ou d'un appel | elles étaient écrites dans la page, et y sont restées |
| les liens entre écrans | ils sont devenus du code de navigation | ils vivaient dans la fonction lecture de l'outil |

Le tableau se remplit individuellement, à la fin de l'atelier.

---

## B. Ce que contient l’archive

<div class="split">
<div class="split-media"><img src="assets/contenu-de-l-archive.svg" alt="Deux zones séparées par une ligne verticale épaisse, la ligne d'archive. À gauche, zone grise « le projet, à la fin des deux jours » : six étiquettes — trois bleues sous « à déposer vous-même » (l'écran voté, la spec versionnée, les décisions d'écran), trois grises en pointillés sous « ce qui n'a jamais été commité » (la conversation avec la machine, les variantes non votées, les captures, dans un fil). À droite, zone à contour bleu épais « l'archive, six mois plus tard » : trois cartes alignées sur les bleues, chacune prolongeant sa flèche — l'écran voté avec un petit écran et « et le prototype, versionné », la spec versionnée avec un fichier et « trois blocs, un fichier », les décisions d'écran avec une liste et « noms · valeurs », « ce qui a été écarté ». Les trois flèches bleues traversent la ligne ; les trois grises s'arrêtent sur une barre posée devant. En bas de la zone de droite : « quelqu'un d'autre peut le refaire »."></div>

Un `.zip` daté ne garde que ce que vous y avez écrit noir sur blanc.

La spec, l'écran voté, la liste des décisions — ce qui est écrit se rejoue.
</div>

---

## C. Note de lecture : les outils écartés, et pourquoi

- Penpot : maquette libre, le CSS écrit par la machine reste visible
- vous n'en ferez rien aujourd'hui, et ce n'est pas demandé
- à regarder un soir, pour la culture : le style reste visible sous la maquette
- règle qui vaut pour eux aussi : ce que la machine écrit joliment reste à relire

---

<!-- _class: statement -->

Le code ne récupère pas une apparence,

il récupère des engagements.

<!-- 25 diapositives · ~14 min de projection (jour 2 : reprise 40 min à 09:00, cours 35 min à 09:40 dont les huit signes, EX-05 joué 55 min à 10:30) · exercices projetés : EX-05 (énoncé + correction) · la reprise du jour 2 (1 diapo) compte dans ce bloc -->

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, une seule diapo.
     Consigne de Robin du 03/12 01:39. -->

## Ce que vous gardez - le passage au code

- Un prototype répond à une **question écrite avant** ; sinon on s'arrête quand « ça ressemble ».
- Relier deux écrans est une décision. Le référentiel a un mot pour ça, **enchaînement**, et ce mot
engage le RGAA.
- **Le fichier qui déclare les dépendances et les commandes est ce qui fait projet** : à lire avant
tout le reste.
- Trois questions au dossier récupéré : **quels composants, d'où viennent les données, où sont les
états.** Elles se répondent avec vos propres outils.
- **Le handoff est un instant, la synchro est une pratique** : un lien ouvert dans les deux sens,
et une relecture nommée avant ce qui est publié.

---

<!-- _class: lead -->

# 06 - Tenez l'écran

## Les capteurs, la dette immédiate, les traces

---
<!-- _class: intercalaire -->

<h2>Sommaire</h2>

- I. Vous surveillez le code
- II. Deux capteurs
- III. La dette immédiate d'une interface générée
- IV. Déclarer l'usage, tenir les traces
- V. Et si l'outil disparaît
- VI. L'atelier de synthèse — la boucle entière, sans être tenus

---

## Six mois plus tard

- Vous rouvrez ce projet dans six mois. Qu'est-ce qui aura survécu ?
- **À main levée** : l'écran généré, la spec, le `DESIGN.md`, le dossier de code, ou le souvenir de la demande ?
- L'outil aura changé de version, de quota, peut-être de prix.
- Ce chapitre ne parle que de ça : ce qui reste quand la machine n'est plus là.

---

<!-- _class: section -->

# I. Vous surveillez le code

## Qui surveille l'écran ?

---

## A. Le code est surveillé. L'écran, regardé.

| Ce qui est surveillé | Par quoi | Ce que le capteur empêche |
| --- | --- | --- |
| La logique | les tests | un calcul faux qui passe inaperçu |
| Les formes des données | le typage | un champ manquant découvert à l'exécution |
| La forme du code | le linter | l'accumulation de styles et les erreurs connues |
| **L'écran** | **vos yeux, une fois, puis plus rien** | **rien de durable** |

- L'écran est la partie du logiciel que vos utilisateurs touchent
- Il est généré : il porte les hypothèses de la machine, et il est beau
- Sa finition donne l'air d'avoir été validé. Personne n'a validé

---

## B. Deux entonnoirs, un seul geste

<div class="flex justify-center"><img src="assets/surveillance-code-et-ecran.svg" alt="Deux entonnoirs. Trois boîtes — Tests, Typage, Linter — convergent vers le cadre « Ce que vous surveillez déjà : le code ». Six boîtes — contraste des textes, focus et tabulation, libellés de formulaire, ce qui déborde en petit écran, Lighthouse, html-validate — convergent vers le cadre « Ce que rien ne surveille : l'écran ». Une liaison pointillée relie les deux cadres, annotée « le même geste sur l'autre objet »." style="width:800px"></div>

---

## C. L'œil ne compte pas comme capteur

- Il juge la finition en même temps que le contenu
- Il se lasse
- Il ne revient pas tout seul, dans trois semaines, vérifier une couleur

Un capteur, au sens où vous l'entendez déjà pour le code : une vérification **hors de vous**, qui rend un verdict **rejouable**.

Rejouable : un collègue change une couleur, le même capteur crie tout seul, sans que personne ait besoin d'y croire.

---

<!-- _class: statement -->

# On ne surveille pas un écran en le regardant mieux

On écrit ce qui doit être vrai, et on le fait contrôler.

---

<!-- _class: section -->

# II. Deux capteurs

## Et voici pourquoi deux

---

## A. Le relevé du 23/11/2026 : dix candidats, deux faits

| Ce que le relevé a trouvé | Conséquence en salle |
| --- | --- |
| 4 candidats sur 10 : le même moteur `axe-core` | les cumuler n'ajoute aucune détection |
| 6 sur 10 : un navigateur de 150 à 300 Mo téléchargé | réseau saturé, atelier mort avant d'avoir commencé |
| 6 sur 10 : Node 22 ou plus exigé | installation qui réussit, plantage au lancement |

- Le point de rupture n'est pas dans l'outil, il est dans la salle
- `npm install` ne demande aucun droit administrateur sur Windows

---

## B. Les deux retenus, et leur limite à chacun

| | html-validate | Lighthouse |
| --- | --- | --- |
| Juge | le fichier que vous avez écrit | ce que le navigateur affiche |
| Voit | balises, attributs, hiérarchie | contraste mesuré, focus, libellés |
| Ne voit pas | ce qui n'apparaît qu'à l'exécution | ce qui n'est pas à l'écran au moment du clic |
| Coût | environ 11 Mo, une ligne de commande | rien : déjà dans les outils du navigateur (`F12`) |

Chacun est aveugle de l'aveuglement de l'autre — c'est exactement pour cela qu'ils sont deux.

---

## C. Deux capteurs, deux objets

<!-- Repère formateur : 06-tenez-ecran.md — § II.B. Le tableau de la diapositive précédente garde l'analyse ; ici on ne montre que les deux objets et le vide entre eux. -->

<div class="flex justify-center">
<img src="assets/deux-capteurs-deux-objets.svg" alt="Deux panneaux disjoints séparés par une bande vide. À gauche, le panneau html-validate, intitulé le fichier, montre une page index.html avec un compteur de lignes et deux lignes de code signalées par leur coordonnée, ligne 14 colonne 7 et ligne 21 colonne 9 ; sous le panneau, l'adresse fichier, ligne, colonne. À droite, le panneau Lighthouse, intitulé le rendu, montre un extrait d'écran avec une réserve d'image, des lignes de texte, un bouton et un champ, et un seul élément encadré par quatre coins ; sous le panneau, l'adresse élément, catégorie. La légende sous l'ensemble dit aucune zone commune." style="max-width: 92%; max-height: 60vh; height: auto;">
</div>

---

## D. html-validate rend `fichier:ligne:colonne`

```bash
npx html-validate rendus/02-recherche-produits/index.html

rendus/02-recherche-produits/index.html
  14:7  error  Form field requires an associated label  input-req-label
  21:9  error  Element "img" requires alternative text  wcag/h37

✖ 2 problems (2 errors, 0 warnings)
```

- Le fichier et la ligne : vous savez où taper
- La règle : vous savez quoi chercher
- Code de sortie non nul : une chaîne d'intégration peut refuser toute seule

---

## E. Lighthouse rend un rapport par catégorie

```text
Lighthouse · Accessibilité
  Libellés et noms             Échoue
    Un champ ne porte pas de nom accessible
      <input name="quantite" ...>       panier.html
  Contraste                    Échoue
    Élément sans rapport de contraste suffisant
      <span class="prix-barre">         panier.css
  Hiérarchie des titres        Réussite
```

- En salle, retenez la catégorie Accessibilité
- L'élément fautif est désigné : c'est ce qui mène à la correction

---

## F. En salle : on sert la page, on ne l'ouvre pas

```bash
cd rendus/02-recherche-produits && npx http-server -p 8000
```

- Lighthouse se lance sur `http://localhost:8000`, jamais sur `file://`
- En `file://` le navigateur refuse une partie des ressources
- Il jugerait une page qui ne s'affiche pas comme une page hébergée : un rapport faux est pire qu'aucun rapport
- Prenez un autre port si le 8000 est pris, et l'adresse qui va avec
- Le kit distribué en salle dit ce qui est installé sur les postes : `npm run valider`, `npm run servir`
- Avant de démarrer : `node -v`, puis `npm run docteur` — il dit si le poste convient

---
## G. Ouvrir le rapport, de bout en bout

<!-- Repère formateur : les libellés exacts des boutons changent d'une version de Chrome à l'autre. On nomme le panneau et la catégorie, pas le bouton. Source : developer.chrome.com, consulté le 04/12/2026. -->

```text
F12                  ouvre les outils du navigateur, sur la poste
onglet Lighthouse    le capteur est déjà là : rien à installer, rien à télécharger
Adresse              http://localhost:8000   la page servie, jamais le double-clic
```

- Les cinq catégories restent cochées par défaut : en salle, on ne lit qu'Accessibilité
- Le lancement prend 30 à 60 secondes : mettez ce temps à profit pour noter l'adresse et l'heure
- Ce sont les items échoués qu'on lit, pas le chiffre du haut : un rapport vert n'est pas un écran accessible
- Une ligne se recopie telle quelle dans la relance : « Libellés et noms, échoue, `<input name="quantite">` »

---


## H. Servir la page, ou n'importe quoi d'autre

<!-- Repère formateur : 06-tenez-ecran.md — § II.B, point de salle. La page du bas a deux lignes manquantes et le même voyant vert que celle du haut. -->

<div class="flex justify-center">
<img src="assets/servir-la-page-ou-nimporte-quoi-dautre.svg" alt="Deux chemins partent d'un même fichier index.html. En haut, la branche servie, avec la commande npx http-server -p 8000 et l'adresse localhost port 8000, aboutit à une page complète dont les quatre lignes de contenu sont toutes pleines. En bas, la branche ouverte par double-clic, avec le protocole fichier local, aboutit à la même page dont deux lignes sur quatre sont hachées et vides. Sous chacune des deux pages, une pastille de capteur au point vert, absolument identique." style="max-width: 92%; max-height: 60vh; height: auto;">
</div>

**Même pastille, deux pages qui ne se ressemblent pas.**

---

## I. Un rapport vert n'est pas un écran accessible

- Les outils automatiques laissent passer environ 30 % des barrières (vue au chapitre des états, avec sa source)
- Un capteur qui ne trouve rien a épuisé ce qu'il sait voir
- Un audit ne juge que l'état affiché — votre écran a quatre états
- À chercher à la main : tabulation, lecteur d'écran, information portée par la couleur seule
- C'est pourquoi l'atelier rend une **correction justifiée**, pas un rapport collé

---

<!-- _class: exercise -->
<!-- Repère formateur : 06-tenez-ecran.md — EX-06, 20 min en individuel, avec débrief -->

# ✏️ EX-06 — Deux capteurs, une correction (20 min, individuel)

1. Récupérez le rendu du voisin — le dossier téléchargé, pas une capture
2. Servez-le en HTTP et lancez **Lighthouse**, catégorie Accessibilité
3. Lancez **html-validate** sur les fichiers du dossier
4. Rendez **une seule correction** : la plus grave, le fichier, la ligne, ce qui change
5. Ajoutez une ligne sur ce qu'aucun capteur n'a trouvé et que vous avez vu, vous

Vous connaissez ce rendu : vous l'avez vu naître. Le voisin d'à côté n'a pas écrit ce code : c'est la seule objectivité disponible en salle.

---

<!-- _class: correction -->
<!-- Repère formateur : 06-tenez-ecran.md — EX-06, « Éléments attendus » et « Erreurs fréquentes » -->

# ✅ EX-06 — Correction & pièges

<div class="cols-2">

<div class="card card-green">
<div class="card-title">Ce qu'on attend</div>

- Deux sorties obtenues, pas deux captures d'écran
- Une correction en trois phrases : quoi, où, ce qui change
- Ce qui empêche d'utiliser l'écran passe avant ce qui l'abîme
- L'étape 5 rapporte quelque chose : bouton muet, état vide absent, message qui accuse

</div>

<div class="card card-pink">
<div class="card-title">L'erreur du chapitre</div>

- Rendre dix lignes de rapport et appeler ça un audit
- Le rapport n'est pas le travail ; la correction justifiée l'est
- Prendre la violation la plus facile parce qu'elle arrive première dans la sortie
- « Corriger » en supprimant l'élément signalé : rapport vert, écran plus pauvre

</div>

</div>

Deux capteurs, une correction justifiée, une ligne sur ce qu'ils n'ont pas vu : c'est le format de travail que vous gardez après le cours.

---
<!-- _class: section -->

# III. La dette immédiate d'une interface générée

---


## A. La dette est là à la sortie de la machine

- Valeurs de style qui dérivent : un bleu posé, dix écrits par l'outil
- Chaque valeur est une décision que vous n'avez pas prise
- Composants dupliqués : chaque copie est un endroit où un correctif n'ira pas
- Fonctionnalités fantaisie : « Favoris » qui ne met rien en favori
- HTML valide, CSS propre, les deux capteurs n'ont rien à signaler : muettement faux
- Rien ne casse aujourd'hui — c'est pour ça que ça se règle maintenant

> Un bouton qui n'est pas dans la spec est une dette, un bouton de la spec qui ne fait rien est un défaut. Les deux se repèrent en relisant l'écran **contre la spec**, jamais contre le rapport.

---
<!-- _class: section -->

# IV. Déclarer l'usage, tenir les traces

---


## A. Ce que le dossier contient déjà

<div class="split">
<div class="split-media"><img src="assets/dette-immediate.svg" alt="Trois panneaux côte à côte. « les valeurs qui dérivent » : dix aplats de bleu presque identiques en deux lignes de cinq, un seul cerclé de noir et légendé « le contrat », sous-légende « un bleu posé / dix écrits par l'outil ». « les composants dupliqués » : trois cartes produit voisines mais légèrement différentes, la première coiffée d'une pastille verte de correction, les deux autres d'une pastille pointillée à point d'interrogation, sous-légende « une copie corrigée / deux, jamais signalées ». « les fonctionnalités fantaisie » : trois boutons — Favoris avec une étoile, Code promo, Voir plus — chacun relié par un trait pointillé qui bute sur un trait plein, avec le mot « rien ». Sous l'ensemble, une plaque : « à l'écran, personne ne voit la dérive »."></div>

Les deux premiers postes se comptent. Une recherche sur les valeurs de couleur et d'espacement donne le nombre de décisions prises sans vous.

Le troisième ne se compte pas : c'est celui qu'aucun des deux capteurs ne surveille.
</div>

---

## B. Un commit pour la machine, un commit pour vous

```text
gen(panier) : export de l'outil de design, aucun fichier retouché
  outil : Google Stitch — export du jour, page unique, HTML + CSS
  statut : relu sur la structure, non relu sur le fond

fix(panier) : nom accessible du champ quantité, d'après la spec
fix(panier) : état vide de la liste, absent de l'export
```

- Un `git diff` entre ces deux commits donne votre travail réel, comptable
- Face à un défaut, vous savez dans quelle couche le chercher
- Datez ce commit, nommez l'outil — pas le mode ni le réglage
- La déclaration reste dans le dépôt : ce qui est généré, vérifié, et **ce qui reste non vérifié**

---
<!-- _class: section -->

# V. Et si l'outil disparaît

---


## A. Et si l'outil disparaît

- Datez : l'outil et la date, dans le commit, le fichier, la déclaration
- Épinglez : la version locale est fixée dans le kit ; chez l'éditeur, on ne peut pas
- Gardez les sorties : le `.zip` est versionné, pas laissé dans Téléchargements
- Ce qui bouge tous les trois mois ne se garde pas : chiffres de l'offre, noms de modes, quotas
- Ce qui se garde, c'est le geste — demander, voir ce que ça coûte, relire, faire contrôler, dater, transférer

**Ce qui ne survivrait pas à la disparition de l'outil doit être dans votre dépôt.**

---

## B. Ce qui survit, et où cela se pose

<div class="split">
<div class="split-media"><img src="assets/ce-qui-survit-a-l-outil.svg" alt="Deux zones et une flèche. En haut, zone au contour pointillé intitulée « chez l'éditeur » : une seule étiquette, « la maquette », avec la mention « elle est empruntée · elle change, ou ferme ». En bas, zone au contour plein intitulée « votre dépôt » : trois colonnes — les trois temps, avec spec(panier), gen(panier), fix(panier) ; les traces, avec sorties des capteurs datées, export .zip versionné, fichier de dépendances ; la déclaration, avec ce qui est généré, ce qui est vérifié et ce qui reste non vérifié. La flèche descend de la zone du haut dans celle du bas et s'intitule « la copie, versionnée et datée »."></div>

Le dépôt ne garde pas ce que l'outil a dessiné : il garde ce que vous avez décidé.

Sans l'outil, le dossier répond quand même : d'où vient chaque couche, ce qui a été contrôlé, ce qui ne l'a pas été.
</div>

---
<!-- _class: section -->

# VI. L'atelier de synthèse — la boucle entière, sans être tenus

---


<!-- _class: exercise -->

## EX-07 - Un écran neuf, de la spec à la trace (60 min, binôme)

**Le seul atelier du cours qui se fait à deux.** Les six autres se font seuls ; celui-ci tient soixante minutes d'affilée sur un seul poste, et sa trace se rend à deux.

**Sujet : « Ce qui sort cette semaine »** — un second écran de *Panier Local*, la demande de Youssef au comptoir : tablette à plat, gants aux mains, une minute pour répondre.

- **12 min** la spec en trois blocs, la valeur de contrôle, les quatre états — l'outil reste fermé.
- **6 min** la demande : spec collée, `DESIGN.md` du chapitre 03 réutilisé sans y toucher.
- **14 min** la sortie contre la spec : en local, servie en HTTP, relue ligne à ligne.
- **10 min** les deux capteurs, **une** correction justifiée.
- **8 min** les trois temps du dépôt ; **10 min** la liste des décisions, et ce qui a été écarté.

**La trace rendue :** la spec versionnée, le dossier généré et vos trois commits datés, les deux sorties de capteurs dans `audits/`, la liste des décisions. Rien n'est noté : le QCM qui suit est la seule note. La correction est collective et projetée avant le QCM.

---

<!-- _class: correction -->

## EX-07 - Sept points de contrôle (correction projetée avant le QCM)

Des points de contrôle, pas des points : l'atelier ne se note pas.

- **L'ordre des commits.** La spec précède la sortie : dans six mois, on saura qui a décidé.
- **La valeur de contrôle.** Neuf lignes sur dix en vente cette semaine ; dix affichées = rien n'a filtré.
- **Le producteur nommé.** Deux « Œufs plein air » chez deux producteurs, à 4,20 € et 4,60 €.
- **Les mots défendus.** Une quantité, « en stock », « épuisé », un total : la base ne sait pas.
- **Vide n'est pas panne.** « Rien ne sort cette semaine » doit donner une issue.
- **Le trajet au comptoir.** Une action par produit, un seul appui, rien sous un survol.
- **La liste des décisions.** Ce qui a été écarté avec sa raison, et ce qui reste non vérifié.

<!-- 24 diapositives · ~34 min de projection (jour 2 : cours 35 min à 11:40 et 30 min à 14:30, EX-06 joué 45 min à 13:30, EX-07 60 min à 15:00) · exercices projetés : EX-06 (énoncé + correction), EX-07 (énoncé + sept points de contrôle) -->

---

<!-- Récapitulatif de fin de chapitre : les Points clés du chapitre, une seule diapo.
     Consigne de Robin du 03/12 01:39. Pas de reprise du « environ 30 % » : il est posé
     au chapitre des états, il n'est pas dit deux fois. -->

## Ce que vous gardez - tenir l’écran

- Un écran que rien ne surveille est du **code non surveillé qui se donne pour un livrable** : le
remède est le même geste que pour le code, pas un regard plus attentif.
- **Deux capteurs, choisis pour ce qu'ils mesurent, ce qu'ils pèsent et ce qu'ils installent** : ils
sont aveugles l'un de l'autre, et sur dix candidats examinés quatre partagent le même moteur, six
téléchargent un navigateur de 150 à 300 Mo.
- La dette d'une interface générée **est là à la sortie de la machine** : tokens qui dérivent,
composants dupliqués, fonctionnalités fantaisie. Elle se règle à l'heure où elle coûte peu.
- **Un commit pour la machine, un commit pour vous** : c'est une preuve, pas une politesse. Datez,
épinglez, gardez les sorties - le seul avenir de l'outil en ligne, c'est votre dépôt.
- **Vous ne signez pas du code que vous n'avez pas lu.** La déclaration dit ce qui a été généré,
par quoi, ce que vous avez vérifié, et **ce qui reste non vérifié** : la plus utile des quatre lignes.

---

<!-- _class: lead -->

# Clôture

Le QCM, la relecture qui reste, et ce que vous emportez.

---

## Le QCM : ce qu'il est

- Seule note du cours, en clôture du jour 2 ; le livrable de salle reste une trace de travail.
- Questions et réponses mélangées à l'affichage : 15 items, dont trois à réponses multiples.
- Une seule tentative, sans IA — consigne de salle, pas verrou technique.
- Trente minutes sur la plateforme, minuteur annoncé en salle.

---

## Le QCM se rend vérifié

- Une réponse qu'on n'a pas relue n'est pas une réponse : c'est une hypothèse.
- Reprenez item par item, comme vous avez repris l'audit : un écart nommé, une correction.
- Gardez du temps pour la relecture : c'est la seconde passe qui décide.

---

## La relecture en quatre axes

- **Composants** — un fichier par écran, un par morceau réutilisé, ou tout dans l'écran racine ?
- **Données** — chaque valeur vient d'un état ou d'un appel, sinon elle voyage en production.
- **États** — vide, chargement, erreur, cas limites : écrits quelque part, obtenus à l'écran ?
- **Accès** — tenu dans le code, ou seulement dessiné ? Que reste-t-il hors du rapport ?

Dossier ouvert et rendu lancé ; les quatre réponses se gardent dans le dépôt.

---

## Ce que vous emportez, et où cela se repose

| Ce que vous gardez | Où cela se repose |
|---|---|
| La spec en trois blocs, versionnée | Vos prochaines demandes d'écran : un fichier, pas un message |
| Les sorties des deux capteurs, datées | Le dossier `audits/` du dépôt : elles remplacent un avis |
| Le rendu, en code, relu hors de l'outil | Vos revues de code : composants, données, états |
| Le kit des capteurs, épinglé | Votre poste : `npm run valider`, et la chaîne refuse toute seule |

---

## La suite, sans date annoncée

- Les annexes du support : fiche des deux outils, pack accessibilité, quatre axes.
- « Aller plus loin », en fin de chapitre : facultatif, sans rapport avec la note.
- Le CDA nomme maquettes, enchaînement et RGAA : ce n'est pas un bonus.
- Un capteur qui garde : la chaîne d'intégration refuse toute seule.
- Un dossier de rapports datés : une courbe se discute, une opinion se subit.
- Aucune date n'est annoncée ici : ce qui se garde, c'est le geste.

---

<!-- _class: statement -->

Le premier matin, un écran et personne pour dire s'il était bon. Maintenant, vous savez quoi demander, et où le montrer.

<!-- 7 diapositives · ~10 min de projection (hors QCM de 30 min, à 16:20 le jour 2) · exercices projetés : aucun -->
