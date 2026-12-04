# AGENTS.md

Règles du lieu pour quiconque - humain ou machine - produit ou répare un écran de ce projet. Une page, cinq rubriques. Elle se relit à chaque session, et avant chaque demande à l'outil.

## Commandes

- Servir les pages : à la racine du projet, `python3 -m http.server 8000` ; l'écran se voit alors sur `http://localhost:8000/rendus/recherche.html`
- Vérifier la structure : `npx html-validate@8 rendus/**/*.html` - version épinglée, pour que la commande rende exactement la même chose d'une machine à l'autre - rendu attendu : zéro erreur. Le `**` est récursif et n'est pas décoratif : sans lui, `rendus/etats/*.html` n'est jamais validé.
- Auditer le rendu : Lighthouse, dans Chrome DevTools, sur l'adresse `localhost` (jamais sur un double-clic de fichier)

Ces trois commandes ne sont pas dues en salle : elles sont la voie de projet. Ce qui reste exigible en salle, c'est ce que dit la spec - un rendu identique ouvert en HTTP et en double-clic ; on le vérifie avec le kit d'atelier, pas en supposant que le protocole ne change rien. Sans ces commandes, « vérifié » veut dire « relu des yeux ».

## Conventions

- Les prix, unités et disponibilités viennent de `specs/donnees/catalogue-extrait.csv`. Jamais réinventés, jamais reconstitués.
- Les valeurs d'écran (couleurs, tailles, espacements, bordures, focus, largeur de contenu) viennent uniquement de `specs/DESIGN.md`. Une valeur absente de cette page est une dette.
- Le panier ne somme pas des prix dont les unités diffèrent : deux lignes d'unités différentes ne s'additionnent pas, elles se listent. Seule la composition écrite dans la spec (panier témoin) a droit à un total.

## Arborescence

- `specs/` - la spec, la charte, les données. S'écrit et se commit **avant** tout appel à l'outil ; on n'y touche pas sans décision écrite.
- `prompts/` - ce qui est envoyé, remonté des sources. Une version conservée d'un prompt ne prouve pas ce qui a été envoyé : la preuve, c'est la sortie brute de l'outil, gardée à côté avec l'outil et la date.
- `rendus/` - ce qui sort de l'outil, tel quel, puis ce qui se corrige ici. Chaque fichier porte la date, l'outil et l'adresse du commit qui l'a posé. Cette fiche s'applique a elle-meme : le fichier conserve dans `rendus/` ne porte aucune des trois, il est anterieur a cette convention, et le README le dit ligne par ligne. L'ecart est declare, ce n'est pas un precedent.
- `rendus/etats/` - les quatre états de l'écran de recherche, un fichier autonome par état, écrits à la main d'après `rendus/recherche.html` pour qu'un audit se lance sur un état à la fois. Date et absence d'outil de génération sont en tête de chaque fichier ; l'adresse du commit ne peut pas y être, le commit venant après l'écriture : l'écart est déclaré dans le README du dossier et dans leur `LISEZ-MOI.md`.
- `controles/` - la fiche de contrôle et les corrections justifiées.
- `captures/` - à créer à la première génération comparée : une capture datée par génération, avec son verdict écrit.

## Interdits

- Pas de bouton, de champ ou d'info hors spec. Favoris, Code promo, « Voir plus » : non.
- Pas d'information ni d'action passables uniquement au survol.
- Pas de blanc pur ni de noir pur ; pas de couleur hors DESIGN.md.
- Jamais de secret ni de donnée personnelle réelle dans ce dossier : il est public. Les noms de producteurs sont fictifs.

## Définition de « fini »

On a le droit de dire « c'est bon » quand la commande de capteur des Commandes rend zéro **et** que, sur l'écran, chaque valeur de contrôle de `specs/SPEC-recherche.md` se retrouve, que les quatre états s'observent en manipulant la page, que le passage manuel d'accessibilité est fait, et que la liste de ce qui a été inventé hors spec est écrite et complétée.

Ce qui reste rouge s'écrit dans la fiche de contrôle, ça ne se tait pas. Une case non passée n'est pas un échec ; un « c'est bon » qui la cache en est un.

Les chiffres ne se recopient pas ici. Ils sont dans la spec, et la spec tient ses nombres du CSV : deux sources d'un même montant finissent par diverger, et c'est la machine qui arbitre.
