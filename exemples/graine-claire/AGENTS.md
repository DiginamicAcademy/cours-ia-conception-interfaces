# AGENTS.md

Règles du lieu pour quiconque - humain ou machine - produit ou répare un écran de ce projet. Une page. Relue à chaque session.

**Le lieu :** La Graine Claire, boutique de jardin en vente directe. Quatre producteurs, commande jusqu'au vendredi, retrait le samedi matin à la boutique.

## Commandes

- Servir les pages : à la racine du projet, `python3 -m http.server 8000` ; l'écran se voit alors sur `http://localhost:8000/rendus/recherche.html`
- Vérifier la structure : `npx html-validate@8 rendus/*.html` - version épinglée, la dernière exigeant Node 22+ - rendu attendu : zéro erreur
- Auditer le rendu : Lighthouse, dans Chrome DevTools, sur l'adresse `localhost` (jamais sur un double-clic de fichier)

## Conventions

- Les prix, unités et disponibilités viennent de `specs/donnees/catalogue-extrait.csv`. Jamais réinventés, jamais reconstitués.
- Les valeurs d'écran (couleurs, tailles, espacements) viennent uniquement de `specs/DESIGN.md`. Une valeur de couleur absente de cette page est une dette.
- Le panier ne somme pas des prix dont les unités diffèrent : un pot de 5 litres et une botte de caïeux ne s'additionnent pas. Seule la composition écrite dans la spec (panier témoin) a droit à un total.

## Arborescence

- `specs/` - la spec, la charte, les données. S'écrit et se commit **avant** tout appel à l'outil ; on n'y touche pas sans décision écrite.
- `rendus/` - ce qui sort de l'outil, puis se corrige ici.
- `captures/` - captures datées, une par génération comparée.
- `audits/` - sorties des capteurs et corrections justifiées.

## Interdits

- Pas de bouton, de champ ou d'info hors spec. Favoris, Code promo, « Voir plus » : non.
- Pas d'information ni d'action passables uniquement au survol.
- Pas de blanc pur ni de noir pur ; pas de couleur hors DESIGN.md.
- Jamais de secret ni de donnée personnelle réelle dans ce dossier : il est public. Les noms de producteurs sont fictifs.

## Définition de « fini »

On a le droit de dire « c'est bon » quand `npx html-validate rendus/*.html` rend zéro **et** que l'écran montre : les neuf lignes en vente de l'extrait (la dixième - l'ail semence, fermée le 15/11 et sans prix - affiche « Fermé »), les deux « Menthe » à deux producteurs et deux prix, les quatre états (vide, chargement, erreur, cas limites), et le panier témoin à 24,80 €. Chaque fois : la liste écrite de ce qui a été inventé hors spec est jointe.
