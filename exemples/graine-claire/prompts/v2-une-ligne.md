# Prompt v2 - le v1 plus UNE ligne

Règle du jeu : entre deux générations, on change **une seule chose**, sinon on ne sait plus laquelle a pris. Et cette ligne ne reste pas dans le chat : elle migre à sa place - dans la spec si c'est du contenu, dans la charte si c'est du style.

## La ligne qu'on ajoute au v1

> Les noms de produit dépassant la largeur de la carte passent à la ligne, sans coupure ni points de suspension.

## Où elle doit migrer, et pourquoi là

Dans la charte, pas dans le prompt : c'est une décision de rendu qui vaut pour tous les écrans du projet, pas une phrase pour cette génération. Elle y a déjà sa place - `specs/DESIGN.md`, Interdit 8 : « Nom de produit coupé ou tronqué par des points de suspension : on passe à la ligne, le nom entier reste lisible. »

Conséquence utile : le v1 reconstruit depuis les sources la contient déjà. **La ligne n'aura pas besoin d'être retapée** - c'est ça, la dette évitée.

## À quel moment on l'écrit

Pas avant d'avoir vu un écart, jamais après sans l'écrire. Ce dossier n'a relancé aucune génération : la ligne est là comme **forme**, pas comme résultat. Quand ta première génération tronque un nom, tu n'inventes pas une consigne neuve dans le chat, tu pointes l'Interdit 8 et tu relances.

## Le tri qui décide où va la correction

| Ce que tu constates sur le rendu | Type de divergence | Où part la correction |
|---|---|---|
| Une chose demandée n'est pas là | contenu manquant | la spec - elle était peut-être trop vague |
| Une chose est là mais ne ressemble pas à la valeur écrite | style non tenu | la charte - ou le prompt, si la charte ne la disait pas |
| Une chose est là sans être demandée | invention | un interdit de plus dans la charte, et on la retire du rendu |
| Une chose franchit un seuil (contraste, taille de cible) | mesure hors seuil | le rendu, tout de suite, avec la valeur relevée |

Écrire « c'est moche » ne se corrige pas. Écrire « 2,02:1 sur le bouton, seuil 4,5:1 » se corrige. La valeur citée ici vient de l'écran de l'exercice 1, pas de celui de cet exemple : une ligne de relance cite la mesure qu'elle a sous les yeux, jamais une mesure d'emprunt.
