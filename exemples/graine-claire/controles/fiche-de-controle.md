# Fiche de contrôle d'un écran

Elle se remplit **après** une génération, jamais avant : avant, c'est la spec. Une ligne vide n'est pas un échec, c'est la place où le verdict va s'écrire. Un verdict sans preuve chiffrée ou datée ne vaut rien ; une preuve sans type de divergence ne se corrige pas.

## A. Conformité à la charte - une ligne par décision

| Décision de la charte | Verdict (tenu / approché / ignoré) | Type (contenu manquant / style non tenu / invention / mesure hors seuil) | Preuve (capture datée ou valeur relevée) | Où part la correction (spec / charte / rendu) |
|---|---|---|---|---|
| Couleur d'action #556b2f | | | | |
| Une seule couleur d'action, une d'alerte, quatre neutres | | | | |
| Échelle d'espacements 4-8-12-16-24-32 | | | | |
| Valeurs déclarées hors échelle (bordures, focus, 520 px) | | | | |
| Trois tailles de texte, deux graisses | | | | |
| Composants autorisés, rien d'autre | | | | |
| Huit interdits | | | | |

« Approché » se chiffre : de combien, sur quel élément. Ça se suit de génération en génération.

## B. Valeurs de contrôle de la spec - une ligne par valeur

| Valeur de la spec | Retrouvée ? | Valeur réellement à l'écran | Type si écart | Où part la correction |
|---|---|---|---|---|
| 9 lignes en vente sur 10 | | | | |
| Les deux « Menthe » côte à côte, 4,60 € puis 5,20 € | | | | |
| Panier témoin = 24,80 € | | | | |
| Laurier sauce - « Catégorie inconnue » | | | | |
| Nom le plus long passé sans coupure | | | | |
| Premier résultat = la ligne fermée, badge « Fermé » | | | | |
| Trois premiers résultats visibles à 1280 x 720 px | | | | |
| Un seul résultat visible à 375 x 667 px | | | | |

## C. Les quatre états

| État | Observé ? | Ce que l'écran dit | Satisfait la phrase de la spec ? |
|---|---|---|---|
| Vide | | | |
| Chargement | | | |
| Erreur | | | |
| Cas limites | | | |

## D. Passage manuel d'accessibilité - les six points

| Point | Fait ? | Valeur ou observation |
|---|---|---|
| Nom accessible de chaque contrôle | | |
| Focus visible sur tous les contrôles | | |
| Ordre de tabulation suit l'ordre de lecture | | |
| Contrastes (4,5:1 texte, 3:1 gros texte et limites) | | |
| Cibles 24 x 24 px CSS | | |
| Hiérarchie des titres sans trou | | |

## E. Items de relance

Gabarit d'un item - un item tient seul, se juge seul, se corrige seul, se revérifie seul. Pas de paragraphes, pas de « globalement c'est bien mais ».

```
1. [nom de l'écart] : mesure constatée (valeur, élément)
   | règle franchie (charte, spec, WCAG)
   | correction attendue
   | périmètre figé (ce que la correction ne doit pas toucher)
2. ...
```

## F. Ce qui reste non vérifié

Une ligne obligatoire. Une génération de soixante minutes ne vérifie pas un écran tout entier ; ne pas l'écrire, c'est signer ce qu'on n'a pas regardé.

- ...

## G. Ce qui a été inventé hors spec

À tenir à jour à chaque génération, en plus des trois items déjà écrits dans la spec. Non demandé = à valider ou à retirer, pas « tant pis, c'est beau ».

- [ ] ...
