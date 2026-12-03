# AGENTS.md

Règles du lieu pour quiconque - humain ou machine - produit ou répare un écran de ce projet. Une page, cinq rubriques. Relue à chaque session.

## Commandes

- Servir les pages : à la racine du projet, `python3 -m http.server 8000` ; l'écran se voit alors sur `http://localhost:8000/rendus/recherche.html`
- Vérifier la structure : `npx html-validate@8 rendus/*.html` - version épinglée, la dernière exigeant Node 22+ - rendu attendu : zéro erreur
- Auditer le rendu : Lighthouse, dans Chrome DevTools, sur l'adresse `localhost` (jamais sur un double-clic de fichier)

Ces trois commandes ne sont pas dues en salle : elles sont la voie de projet. Sans elles, « vérifié » veut dire « relu des yeux ».

## Conventions

- Les prix, unités et disponibilités viennent de `specs/donnees/catalogue-extrait.csv`. Jamais réinventés, jamais reconstitués.
- Les valeurs d'écran (couleurs, tailles, espacements, bordures, focus, largeur de contenu) viennent uniquement de `specs/DESIGN.md`. Une valeur absente de cette page est une dette.
- Le panier ne somme pas des prix dont les unités diffèrent : un pot de 5 litres et une botte de caïeux ne s'additionnent pas. Seule la composition écrite dans la spec (panier témoin) a droit à un total.

## Arborescence

- `specs/` - la spec, la charte, les données. S'écrit et se commit **avant** tout appel à l'outil ; on n'y touche pas sans décision écrite.
- `prompts/` - ce qui est réellement envoyé. On remonte à la source et on remonte le fichier, on ne l'invente pas deux fois.
- `rendus/` - ce qui sort de l'outil, tel quel, puis ce qui se corrige ici.
- `controles/` - la fiche de contrôle et les corrections justifiées.
- `captures/` - à créer à la première génération comparée : une capture datée par génération, avec son verdict écrit.

## Interdits

- Pas de bouton, de champ ou d'info hors spec. Favoris, Code promo, « Voir plus » : non.
- Pas d'information ni d'action passables uniquement au survol.
- Pas de blanc pur ni de noir pur ; pas de couleur hors DESIGN.md.
- Jamais de secret ni de donnée personnelle réelle dans ce dossier : il est public. Les noms de producteurs sont fictifs.

## Définition de « fini »

On a le droit de dire « c'est bon » quand la commande de capteur des Commandes rend zéro **et** que, sur l'écran, chaque valeur de contrôle de `specs/SPEC-recherche.md` se retrouve, que les quatre états s'observent en manipulant la page, que le passage manuel d'accessibilité est fait, et que la liste de ce qui a été inventé hors spec est écrite et complétée.

Les chiffres ne se recopient pas ici. Ils sont dans la spec, et la spec tient ses nombres du CSV : deux sources d'un même montant finissent par diverger, et c'est la machine qui arbitre.
