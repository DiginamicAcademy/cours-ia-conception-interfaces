# Comptes rendus d'audit - modèle

Deux capteurs, un usage : leur sortie n'est pas un score à coller, c'est une liste d'items à traiter. Une correction à justifier, pas un rapport à coller.

## html-validate (structure du fichier)

Commande : `npx html-validate@8 rendus/*.html` (depuis la racine du projet ; version épinglée, la dernière exige Node 22+).
Ce qu'il juge : la structure HTML, avec `fichier:ligne:colonne` et un code de sortie exploitable par une CI.
Ce qu'il ne juge pas : le rendu réel, le contraste calculé, la pertinence d'un libellé.

Sortie obtenue sur `rendus/recherche.html` (03/12/2026) : voir `html-validate-2026-12-03.txt` dans ce dossier. Zéro erreur attendu ; toute ligne ajoutée ici est un item de relance.

## Lighthouse (rendu réel)

Lancement : Chrome DevTools > Lighthouse, sur l'adresse servie `http://localhost:8000/rendus/recherche.html`.
Ce qu'il juge : contraste réellement calculé, focus réellement atteignable, libellés réellement associés.
Ce qu'il ne juge pas : environ 30 % des barrières d'accessibilité (chiffre GDS) - la pertinence des libellés pour l'usage réel, les boutons fantaisie (muettement faux, parfaitement valides).

**Un rapport vert n'est pas un écran accessible.** Le passe manuel reste dû : nom accessible de chaque contrôle, focus visible, ordre de tabulation, contrastes (4,5:1 courant, 3:1 gros), cibles 24x24 px CSS, hiérarchie de titres sans trou.

## Modèle d'item de correction

Chaque item relevé d'un capteur se note ainsi (format de `prompts/relance.md`) :

> **[Nom de l'écart]** : mesure constatée | seuil ou règle franchie | correction attendue | périmètre figé.

Exemple tiré de la génération de ce dossier :

> **Nom de produit tronqué** : « Kiwi 'Jenny', femelle... » relevé sur la carte du Verger de Saint-Côme | Interdit 8 de la charte | passage à la ligne complet | ne touche ni aux couleurs, ni au panier, ni à l'ordre.

## Grille de conformité à la charte (à remplir entre deux générations)

| Décision de la charte | Verdict (tenu / approché / ignoré) | Preuve (capture datée ou valeur relevée) |
|---|---|---|
| Couleur d'action #556b2f | | |
| Échelle d'espacement 4-8-12-16-24-32 | | |
| Trois tailles de texte 16/18/24 | | |
| Composants autorisés seuls | | |
| Interdits (aucun survol seul, aucun bouton hors spec) | | |

« Approché » se chiffre : de combien, sur quel élément. Ça se suit de génération en génération, dans `captures/`.
