# Relance - format pour un écran

Même logique que la relance à quatre lignes du code (ce qui est bon / l'écart / la contrainte / le périmètre), avec un format propre à l'objet : une **liste numérotée d'items indépendants**, chaque item tenant seul. Pas de paragraphes, pas de « globalement c'est bien mais ».

## Gabarit

1. [Nom de l'écart] : mesure constatée (valeur, élément) | seuil ou règle franchie (charte, spec, WCAG) | correction attendue | périmètre figé (ce que la correction ne doit pas toucher)
2. ...

Chaque item se juge seul, se corrige seul, se revérifie seul.

## Grille de conformité à la charte (une ligne par décision)

| Décision de la charte | Verdict | Preuve |
|---|---|---|
| Couleur d'action #556b2f | tenu / approché / ignoré | capture datée ou valeur CSS relevée |
| Échelle d'espacement | tenu / approché / ignoré | ... |
| Composants autorisés | tenu / approché / ignoré | ... |

« Approché » se chiffre : de combien, sur quel élément. Ça se suit de génération en génération.

## Exemple d'items remplis (le cas réel de ce dossier)

1. Nom de produit tronqué : « Kiwi 'Jenny', femelle... » relevé sur la carte du Verger de Saint-Côme | Interdit 8 de la charte : pas de troncature | passage à la ligne complet du nom | ne touche ni aux couleurs, ni au panier, ni à l'ordre des résultats.
2. Champ de recherche sans label visible : placeholder seul, relevé à l'inspecteur | Spec : label associé ; WCAG 3.3.2 | label « Plante ou producteur » visible au-dessus du champ | ne pas réorganiser la page.

## Ce qui accompagne toujours la relance

La liste de ce qui a été inventé (spec, dernière section), complétée. Non demandé = à valider ou à retirer, pas « tant pis, c'est beau ».
