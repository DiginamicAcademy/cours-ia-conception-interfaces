# Fiche de contrôle d'un écran

Elle se remplit **après** une génération, jamais avant : avant, c'est la spec. Une ligne vide n'est pas un échec, c'est la place où le verdict va s'écrire. Un verdict sans preuve chiffrée ou datée ne vaut rien ; une preuve sans type de divergence ne se corrige pas.

## A. Conformité à la charte - une ligne par décision

| Ce qui doit changer | Ce que je regarde pour le savoir | Attendu | Obtenu | Verdict | Type | Où part la correction |
|---|---|---|---|---|---|---|
| Couleur d'action #556b2f | CSS du bouton, du focus | le code exact du tableau | | | | |
| Deux couleurs portent un sens (action, alerte) ; les neutres ne se comptent pas | CSS complet, couleur par couleur | six valeurs au tableau, deux porteuses de sens | | | | |
| Échelle d'espacements 4-8-12-16-24-32 | CSS des marges et paddings | une valeur de l'échelle | | | | |
| Valeurs déclarées hors échelle (bordures, focus, 520 px) | CSS des bordures et du focus | 1, 2, 3, 4 px et 520 px | | | | |
| Trois tailles de texte, deux graisses | CSS des textes | 16, 18, 24 px ; 400, 700 | | | | |
| Couples fond et texte autorisés | contraste mesuré de chaque couple rendu | celui de la table de la charte | | | | |
| Composants autorisés, rien d'autre | la page, composant par composant | la liste du § 4 | | | | |
| Huit interdits | la page, un interdit à la fois | aucun franchi | | | | |

Verdicts : tenu / approché / ignoré. « Approché » se chiffre : de combien, sur quel élément. Ça se suit de génération en génération.

**Type** : contenu manquant (la spec ne le disait pas), style non tenu (la charte le disait), invention (rien ne le demandait). Le cours ferme la liste à ces trois-là. Une quatrième valeur circule dans ce dossier, « mesure hors seuil », pour les lignes chiffrées qu'aucun des trois ne classe : c'est une extension de l'exemple, pas une règle du cours.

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
| Contrastes (4,5:1 texte, 3:1 limites d'interface) | | |
| Cibles 24 x 24 px CSS | | |
| Hiérarchie des titres sans trou | | |

## E. Items de relance

Gabarit d'un item - un item tient seul, se juge seul, se corrige seul, se revérifie seul. Pas de paragraphes, pas de « globalement c'est bien mais ». Les quatre points sont dans cet ordre, et le quatrième est celui qu'on saute.

```
1. [ce qui ne va pas, localisé] : [mesure constatée - valeur, élément] ; règle franchie (charte, spec, WCAG)
   | ce qui est attendu, écrit comme je l'aurais fait
   | périmètre figé (ce que la correction ne doit pas toucher)
   | ce que je regarderai après, et où
2. ...
```

## F. Ce qui reste non vérifié

Une ligne obligatoire. Une génération de soixante minutes ne vérifie pas un écran tout entier ; ne pas l'écrire, c'est signer ce qu'on n'a pas regardé.

- ...

## G. Ce qui a été inventé hors spec

À tenir à jour à chaque génération, en plus des trois items déjà écrits dans la spec. Non demandé = à valider ou à retirer, pas « tant pis, c'est beau ».

- [ ] ...

## H. Reste à redemander

Ce que l'écran attend et que ni la spec ni la charte ne portent : un état que personne n'a décrit, une donnée qu'aucune ligne ne nomme, un comportement après une action. Cette ligne alimente le prompt suivant - ce n'est pas une relance, c'est une source à compléter.

- ...
