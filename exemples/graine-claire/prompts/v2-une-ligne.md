# Prompt v2 - le v1 plus UNE ligne

Règle du jeu : entre deux générations, on change **une seule chose**, sinon on ne sait plus laquelle a pris. Et cette ligne ne reste pas dans le chat : elle migre à sa place - dans la spec si c'est du contenu, dans la charte si c'est du style.

## La ligne ajoutée au v1

> Les noms de produit dépassant la largeur de la carte passent à la ligne, sans coupure ni points de suspension.

## Pourquoi cette ligne-là

Le premier rendu tronquait « Kiwi 'Jenny', femelle autofertile » en « Kiwi 'Jenny', femelle... ». Le nom est une donnée de la base, pas un ornement : le couper, c'est retirer une information de la spec. C'est une décision de style : elle a donc sa place dans la charte.

## Où elle a migré

`specs/DESIGN.md`, Interdit 8 : « Nom de produit coupé ou tronqué par des points de suspension : on passe à la ligne, le nom entier reste lisible. » Désormais, le v1 reconstruit depuis les sources la contient déjà : la ligne n'a plus besoin d'être retapée.
