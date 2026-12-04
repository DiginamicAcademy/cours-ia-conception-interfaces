# Quatre états, quatre pièces

L'écran de recherche de La Graine Claire, tel que le montre `../recherche.html`, porte ses quatre états derrière des clics. Ici, chaque état est une page entière, ouverte directement dans l'état qu'elle montre. Ce sont des pièces à observer et à projeter, pas des maquettes à corriger.

## Pourquoi une page par état

- Un audit se lance sur un état à la fois (chapitre 04, section I). Une page qui s'ouvre sur l'écran plein ne montre ni son vide, ni son chargement, ni son erreur, et un clic qu'on demande à l'auditeur est un état qu'il peut ne pas voir.
- Les quatre pages sont le même écran : même charte, même structure, même vocabulaire. Seule la partie qui décrit l'état change.
- Chaque état d'ouverture est écrit dans le HTML de sa page : on n'a rien à cliquer pour le voir. Une recherche lancée à la main passe, elle, par le chargement, pour que la machine à états du cours se démontre en salle.

## Les quatre pièces

### recherche-normal.html

- L'écran au repos, champ vide, avec les dix lignes du catalogue de la semaine, dont neuf en vente.
- Le repère annonce 10 lignes au catalogue, 9 en vente et 1 fermée. L'ordre est celui de la spec, alphabétique par produit puis par producteur, donc la ligne fermée ouvre la liste, avec son badge Fermé et sans bouton d'ajout.
- Les deux Menthe tombent côte à côte, 4,60 € chez Jardin de Beaulieu puis 5,20 € chez Pépinière du Val Vert, et le panier attend sa première ligne.

### recherche-chargement.html

- L'état de chargement seul, tel qu'il s'affiche pendant que les résultats arrivent.
- Trois formes de remplacement tiennent la place des fiches, sans aucun texte, et une phrase dit ce qui est en cours dans une zone que le lecteur d'écran annonce.
- Le bouton Rechercher est neutralisé et grisé, la liste porte l'attribut `aria-busy`, rien ne permet de demander deux fois la même chose, et Annuler la recherche ramène l'écran au catalogue complet sans quitter le fichier : c'est l'échappatoire que demande le cours quand l'attente se prolonge.

### recherche-vide.html

- Une recherche sans correspondance, avec la requête "romarin" écrite dans le champ, là où l'utilisateur la lit et peut la corriger.
- Les trois choses que le cours exige sont dans le même bloc : le fait en titre, l'explication courte avec le nombre de lignes et de producteurs, la sortie.
- La sortie est un bouton et non une phrase. Il ramène tout le catalogue de la semaine, et la pièce devient alors l'état normal.

### recherche-erreur.html

- La panne du catalogue, sans qu'aucun chiffre soit inventé pour combler le vide.
- Les trois informations y sont : ce qui a échoué, le refus qui vient du serveur et non de la recherche de l'utilisateur, l'unique action de relance. Le bouton Rechercher est neutralisé pour qu'il ne reste pas deux actions concurrentes.
- Relancer repasse par le chargement, rend le catalogue et laisse le focus sur la phrase de chargement, pas sur le corps de la page.

## Ce qui est écrit en dur, ce qui est dessiné

- Écrit dans le HTML, sans passer par le script : le bandeau de légende, tout le bloc d'état de la pièce vide, tout le bloc d'erreur, les trois formes de remplacement du chargement, la neutralisation des boutons, et le repère de compte des pièces normale et vide.
- Dessiné par le script, une fois, au chargement : la liste des dix fiches de la pièce normale, et le panier, qui est vide au départ. Ailleurs, le script ne touche ni la liste ni la zone d'état tant qu'on ne clique pas ; seul le panier est redessiné quand on y ajoute une plante ou qu'on le vide.
- Déclenché par l'utilisateur, et seulement par lui : la recherche et la relance, qui montrent un chargement de 400 ms avant le résultat, comme `../recherche.html` ; l'annulation ramène le catalogue sans attendre.
- Le nombre de résultats n'est pas seulement affiché : il est dans la zone que le lecteur d'écran annonce, pour qu'une recherche dise son compte à voix haute et pas seulement à l'œil.

## Ce qui n'est pas dans ces pages

- **Aucun bouton de simulation.** Simuler une panne et rejouer le panier témoin n'existent pas ici : l'état est celui de l'ouverture. Vider le panier, lui, reste : la spec le compte parmi les actions de l'écran, et il est neutralisé tant que le panier est vide ou que l'écran est en attente ou en erreur.
- **Aucune note de construction.** Les sections "Contrôles de cet écran" et "Ce qui a été inventé hors spec" de `../recherche.html` sont des notes pour le formateur, pas un écran. Ce qu'elles disent d'utile est repris plus haut.
- **Aucune ressource distante, aucun appel réseau, aucune feuille de style liée.** Un fichier, un double-clic, aucun serveur, rien à installer sur un poste apprenant.

## Le bandeau du haut, et la provenance

Chaque pièce commence par un bandeau hors de la zone de l'écran, qui dit quelle pièce on regarde et rappelle qu'il s'agit d'une pièce d'exemple. Avec le titre de l'onglet, qui nomme le même état, c'est la seule chose qui nomme la pièce ; tout le reste de l'écran est identique d'un fichier à l'autre, à la partie d'état près.

La provenance est en tête de chaque fichier : écrit à la main le 04/12/2026, d'après `../recherche.html`, sans outil de génération. L'adresse du commit n'y est pas et ne peut pas y être : le commit qui pose ces fichiers vient après leur écriture. C'est l'écart, il est aussi déclaré dans le `README.md` du dossier.

## Décisions prises pour ces pièces

- L'ordre des résultats suit la spec (produit puis producteur), ce que `../recherche.html` ne fait pas. La ligne fermée du catalogue ouvre donc la liste au lieu de la fermer.
- Les dates de disponibilité gardent le format de `../recherche.html` (2026-09-15) et non celui du croquis de la spec (15/03/2027).
- Le bouton Rechercher est neutralisé dans l'état d'erreur, pour qu'une seule action reste offerte.
- Le bandeau de légende n'emploie que des jetons de la charte : fond de zone, texte courant, filet gris de 2 px, 16 px. Il est hors de l'écran, donc il ne prend pas de place dans la largeur de contenu.
- **Une seule valeur sort de la charte, et elle est dite ici** : le gris #98938a en remplissage des formes de remplacement du chargement. `DESIGN.md` le donne pour les bordures et pour le libellé d'un bouton neutralisé, pas pour remplir une forme ; le cours demande pourtant des formes grises. C'est la dette assumée de ces pièces.
- Les trois écarts de comportement relevés à la relecture sont annulés, pas contournés : deux clics sur la même plante ajoutent deux lignes comme dans `../recherche.html`, la ligne fermée garde la phrase de la source avec le mot Fermé, et le panier s'affiche en cartes à titre, comme dans l'écran d'origine.
- Le focus suit l'origine du geste : une recherche soumise laisse l'utilisateur dans le champ pour affiner, tandis qu'une action de la page (Relancer, Annuler la recherche, Voir tout le catalogue) pose le focus sur la zone d'état, qui survit au changement de contenu.
- Une recherche sans correspondance lancée depuis la pièce normale rend exactement l'état vide de la pièce dédiée : le fait, l'explication courte et le même bouton de sortie. Un écran qui rend une liste vide sans un mot serait le défaut que le cours décrit.

## Écarts qui restent avec l'écran d'origine

Tout le reste du style est celui de `../recherche.html`, valeurs comprises : étiquette et boutons en 700, `min-width` de 24 px, champ à 12 px de marge intérieure, cartes à 12 px de marge basse, `.outils` pour les rangées d'outils et `.actions` pour les rangées de fiche, prix en `<strong class="prix">` à 700. Ce qui suit s'en écarte, et rien d'autre.

- Le conteneur `.ecran` et le bandeau `.legende` n'existent pas dans l'original : ils servent à poser le bandeau hors de la zone de l'écran. Leurs valeurs sont des jetons de la charte.
- Les formes de remplacement du chargement (`.barre`, `.squelette`) sont nouvelles, et leur gris en remplissage est la dette dite plus haut.
- Le repère de compte est placé dans la zone d'état pour être annoncé ; dans l'original il est juste en dessous du titre.
- La note "Pas de total" est hors de la liste du panier, là où l'original la glissait dans le `<ul>`, ce qu'un paragraphe dans une liste ne permet pas.
- `:focus-visible` s'applique aussi à `[tabindex="-1"]`, la zone d'état qui reçoit le focus.
- Les boutons secondaires `.outil` ont disparu avec les boutons de simulation qu'ils habillaient ; Vider le panier est un bouton standard, et son état neutralisé suit `button[disabled]` de l'original.

## Voir dans le cours

- [États et accessibilité](../../../../04-etats-et-acces.md) - section I, les quatre états et ce que chacun doit dire.
- [La spec de l'écran](../../specs/SPEC-recherche.md) - les valeurs de contrôle et les quatre états tels que la spec les nomme.
- [La charte](../../specs/DESIGN.md) - les jetons repris ici, avec l'unique dette dite plus haut.
- [Le rendu d'origine](../recherche.html) - la page dont ces pièces reprennent le contenu, le style et le vocabulaire.
