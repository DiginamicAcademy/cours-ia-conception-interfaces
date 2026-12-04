# SPEC - Écran de recherche de plantes

Écrite avant tout appel à l'outil. C'est elle qui fait foi, pas la conversation.

## Surface produit

- Un champ de recherche (sur le nom du produit **et** sur le nom du producteur) et une liste de résultats.
- Chaque résultat affiche : nom du produit, producteur, catégorie, prix avec son unité, période de disponibilité. Rien d'autre.
- Ordre des résultats : alphabétique par **produit**, puis par producteur. La base ne classe pas « au mieux » ; elle ne connaît pas la demande. Motif du choix : « Hiérarchie retenue, hiérarchie écartée », plus bas.
- Visible sans défiler à **1280 x 720 px** : le champ de recherche et les trois premiers résultats. À **375 x 667 px** : le champ et le premier résultat. Ces deux paires de dimensions sont la référence de contrôle ; sans elles, « sans défiler » ne se vérifie pas.
- Les données viennent de `specs/donnees/catalogue-extrait.csv` (10 lignes, figée le 03/12/2026) et en viennent telles quelles : l'écran ne calcule aucun prix, n'invente ni produit, ni producteur, ni catégorie. Une valeur absente du fichier n'a rien à faire à l'écran.
- Actions : ajouter une ligne au panier, vider le panier. Le panier liste ses lignes et n'additionne rien : le seul montant écrit à l'écran est celui que cette spec donne tout fait - le panier témoin des « Valeurs de contrôle », dont le total est une donnée de la spec, pas un calcul de l'écran. Ajouter une ligne se voit tout de suite : la ligne paraît dans le bloc Panier, le repère de résultat ne bouge pas, rien d'autre à l'écran ne change.
- Une ligne fermée à la vente reste visible, marquée « Fermé », sans bouton d'ajout.

### Croquis (il compte pour une ligne de spec)

```
+------------------------------------------------------+
| La Graine Claire                                     |  titre d'écran
+------------------------------------------------------+
| Plante ou producteur                                 |  label, au-dessus
| [________________________________________]           |  champ
+------------------------------------------------------+
| 9 lignes en vente cette semaine                      |  repère de résultat
+------------------------------------------------------+
| +--------------------------------------------------+ |
| | Nom du produit            9,80 €/pot 9 x 9       | |  carte de résultat
| | Producteur · Catégorie                           | |
| | Du 01/09/2026 au 15/03/2027    [ Ajouter ]        | |
| +--------------------------------------------------+ |
|   (même carte, répérée ; ligne fermée = badge        |
|    « Fermé », pas de bouton d'ajout)                 |
+------------------------------------------------------+
| Panier                                               |
| - 2 x Hellebore 'Onyx Niger' (Beaulieu)              |
| - 1 x Menthe (Val Vert)                [ Vider ]      |
+------------------------------------------------------+
```

Ordre de lecture : titre, champ, repère de résultat, cartes, panier. **Une seule colonne à toutes les largeurs** : pas de grille à deux colonnes, pas d'empilement latéral.

### Hiérarchie retenue, hiérarchie écartée

- **Retenue - produit, puis producteur.** Le client arrive avec une plante et veut savoir qui la vend, à quel prix. Trié par produit, les deux « Menthe » (4,60 € et 5,20 €) tombent l'une contre l'autre : la comparaison se fait d'un coup d'œil, et la valeur de contrôle « les deux Menthe côte à côte » est satisfaisable.
- **Écartée - producteur, puis produit** (la découpe dont la boutique vit : quatre producteurs, quatre étals). Écartée parce qu'elle sépare les deux « Menthe » en deux groupes éloignés : pour comparer deux prix sur la même plante, il faut sauter d'un groupe à l'autre, et la valeur de contrôle « côte à côte » devient impossible à écrire, donc impossible à vérifier.

## Contexte d'usage

- Qui : les trois personnes de la boutique, et les clients jardiniers qui consultent avant le retrait du samedi.
- Chloé, maraîchère saisonnière : téléphone dans la voiture en circuit court, réseau par coupures ; un pouce, grandes cibles, une main occupée.
- Marc, jardinier retraité : clavier et agrandissement à 150-200 % ; tout doit se piloter sans souris et rester lisible agrandi.
- Inès, vendeuse à la boutique : poste partagé, navigateur partagé sans profil enregistré ; rien à installer, rien à retenir entre les sessions.
- La première chose que chacun vient faire : retrouver une plante, savoir qui la vend et à quel prix, l'ajouter au panier avant vendredi soir.
- Fréquence : occasionnelle, souvent en parallèle d'autre chose (la caisse, la route). L'écran ne doit rien promettre que la base ne sache tenir.

## Contraintes et goût

- Technique : un seul fichier HTML (HTML + CSS + JS inline), ouvrable en double-clic **et** rendu identique servi en HTTP. Pas d'installation, pas d'appel réseau, pas de dépendance.
- Style : la charte `specs/DESIGN.md`, appliquée à la lettre.
- Pas d'icônes, pas d'images, pas de design system.
- Accessibilité : RGAA 4.1.2 / WCAG 2.2 niveau AA ; capteurs automatiques plus les six points manuels.
- Goût : pépinière, dense en information, sobre. Pas de bannière décorative, pas d'accroche marketing.

## Frontière - ce qui n'est pas demandé

Paiement, comptes clients, fiche produit détaillée, espace producteur, livraison, points de retrait multiples, mentions légales. Ces écrans ne se font pas ici et ne sont pas annoncés à l'écran.

## Valeurs de contrôle - à retrouver à l'écran

- L'extrait compte 10 lignes de données (11 lignes physiques, en-tête comprise). **9 lignes sont en vente** sur la semaine de référence (30/11 - 06/12/2026) ; « Ail violet de Brignoles, semence » a sa dernière journée de disponibilité au 15/11 - fin inclusive, donc fermée à partir du 16 - et n'a pas de prix : les deux défauts portent sur la même ligne.
- « Menthe » existe chez deux producteurs, à deux prix : 5,20 € (Pépinière du Val Vert) et 4,60 € (Jardin de Beaulieu). Nommer le produit sans nommer le producteur ne désigne rien.
- Panier témoin : **2 pots d'hellébore 'Onyx Niger' (Jardin de Beaulieu) + 1 pot de menthe (Pépinière du Val Vert) = 24,80 €**. C'est une valeur de contrôle, pas une valeur d'affichage : elle doit se retrouver à l'écran.
- La ligne sans catégorie (Laurier sauce) affiche « Catégorie inconnue », pas un blanc.
- Le nom le plus long (« Kiwi 'Jenny', femelle autofertile ») compte plus de cinq fois le plus court (« Menthe ») et doit passer sans être coupé.
- **Ordre** : trié par produit, le premier résultat est « Ail violet de Brignoles, semence » - donc une ligne fermée, avec badge « Fermé » et sans bouton d'ajout ; les deux « Menthe » occupent les 8e et 9e places, dans cet ordre : Beaulieu 4,60 €, puis Val Vert 5,20 €. L'ordre se vérifie en premier : il ne coûte qu'un coup d'œil et il est le seul que la machine ait une chance de manquer.

## Les quatre états

1. **Vide** - rien de tapé : l'écran dit pourquoi il n'y a rien et par où commencer.
2. **Chargement** - pendant le filtrage : indication visible + bouton « Ajouter » neutralisé.
3. **Erreur** - catalogue indisponible (bouton de simulation fourni) : dire ce qui a échoué, que c'est rattrapable, et quoi faire (« Relancer »).
4. **Cas limites** - le nom le plus long passe à la ligne sans coupure ; les décimales à la française ; les deux « Menthe » visibles côte à côte ; la ligne sans catégorie nommée.

## Définition de « fini » pour cet écran

1. `npx html-validate@8 rendus/**/*.html` rend zéro. Le `**` est récursif : avec `rendus/*.html`, les pièces de `rendus/etats/` ne sont jamais validées.
2. Chaque valeur de contrôle ci-dessus se retrouve à l'écran.
3. Les quatre états s'observent en manipulant la page.
4. Le passage manuel d'accessibilité est fait : nom accessible, focus visible, ordre de tabulation, contrastes, cibles 24x24 px CSS, hiérarchie des titres.
5. La liste de ce qui a été inventé est écrite et complétée.

## Ce qui a été inventé hors spec - à tenir à jour à chaque génération

- [ ] Bouton « Relancer » dans l'état d'erreur : la spec exige une erreur rattrapable ; le mot du bouton est un choix.
- [ ] Forme du chargement (barres de squelette) : la spec exige une indication rassurante ; la forme est un choix.
- [ ] Libellé « Catégorie inconnue » : la spec exige de nommer le manque ; le libellé est un choix.
- [ ] Bouton « Annuler la recherche » dans l'état de chargement : la spec exige une échappatoire au-delà de quelques secondes ; le mot et sa place sont un choix.
- [ ] Bouton « Voir tout le catalogue de la semaine » dans l'état vide : la spec exige une sortie ; le libellé est un choix.

Deux écarts assumés par les pièces de `rendus/etats/`, un par état, et ils ne sont pas des inventions à corriger :

- Le chargement n'a aucun bouton « Ajouter » à neutraliser : la liste est remplacée par des formes de remplacement, donc aucun bouton n'existe pendant l'attente. C'est plus fort que la demande du point 2 ci-dessus, pas moins.
- L'état d'erreur n'a pas de bouton de simulation : la pièce est l'état lui-même, elle s'ouvre en erreur et n'a pas à la provoquer.
