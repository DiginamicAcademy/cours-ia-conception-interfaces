# DESIGN.md - Charte de la Graine Claire

Cinq listes. Ce fichier se relit **avant** chaque demande, pas après la déception. Il se réutilise sans y toucher d'un écran à l'autre : le retoucher à chaque écran, c'est organiser soi-même la dérive des styles.

**Relu le 04/12/2026 avant la reprise de cet exemple.** Référence : la carte produit d'une pépinière en vente directe - titre, producteur, catégorie, prix avec son unité, période de disponibilité. La fiche d'extrait de ce dépôt, `specs/donnees/catalogue-extrait.csv`, figée le 03/12/2026, en tient lieu. Aucune capture de référence n'est jointe à ce dossier : il n'en a pas prise, et il ne le dit pas autrement.

## 1. Couleurs (hexadécimal + rôle)

| Rôle | Valeur | Où |
|---|---|---|
| Action (accent) | #556b2f | boutons, focus |
| Texte courant | #2d2a26 | tout le texte |
| Fond de page | #f6f4ee | page entière |
| Fond de carte / zone | #fffef8 | résultats, panier, messages |
| Erreur / alerte | #a13a2f | état d'erreur, badge « Fermé » |
| Désactivé / bordure | #98938a | bouton neutralisé, bordure de champ et de carte |

**Couples fond et texte autorisés**, mesurés sur les valeurs du tableau. Un couple que cette table ne liste pas est une dette, comme une couleur hors du tableau :

| Couple | Ratio mesuré | Ce qu'il autorise |
|---|---|---|
| #2d2a26 sur #f6f4ee | 12,98:1 | tout le texte courant de la page |
| #2d2a26 sur #fffef8 | 14,13:1 | le texte des cartes, du panier, des messages |
| #556b2f sur #f6f4ee | 5,41:1 | libellé d'accent posé sur la page |
| #556b2f sur #fffef8 | 5,89:1 | libellé d'accent posé sur une carte |
| #fffef8 sur #556b2f | 5,89:1 | le texte du bouton d'action |
| #a13a2f sur #fffef8 | 6,57:1 | le message d'erreur et le badge « Fermé » |
| #fffef8 sur #98938a | 3,02:1 | le libellé du bouton neutralisé : seul texte porté par le gris de toute la page - sous le 4,5:1, que l'exception de WCAG 1.4.3 pour les composants désactivés autorise, et que cette table écrit plutôt que de la laisser découverte |

**La couleur ne porte jamais, seule, une information.** Un statut s'écrit en mots : le badge dit « Fermé », il n'est pas seulement rouge ; une ligne sans prix dit qu'elle n'a pas de prix, il ne suffit pas de laisser la place vide. Le chapitre 03 l'écrit (I.C) ; la fiche de contrôle le fait vérifier à l'écran, avant que la charte s'en félicite.

Compte : **deux** couleurs veulent dire quelque chose, une d'action et une d'alerte. Les neutres ne se comptent pas - le chapitre 03 l'écrit (I.C), ce fichier l'applique : texte, fond de page, fond de carte et gris de bordure sont des variations d'une même échelle de clarté, pas des couleurs de plus. Blanc et noir n'y figurent même pas : deux bornes qu'on n'emploie pas.

Une valeur couleur dans le CSS qui n'est pas dans ce tableau est une dette, même « à deux digits près ». Ni blanc pur (#ffffff), ni noir pur (#000000).

**Borne d'emploi du gris #98938a.** Le gris porte deux choses : des bordures, et le libellé d'un bouton neutralisé. Ce second usage est le seul texte posé sur du gris de toute la page, et il mesure **3,02:1** - sous le 4,5:1 du texte courant, ce que l'exception de WCAG 1.4.3 pour les composants désactivés admet, mais qu'une charte écrit au lieu de le laisser découvert. Partout ailleurs le gris ne touche pas au texte : en texte sur le fond de page il tombe à **2,78:1**, sous le seuil - une mention secondaire s'écrit en #2d2a26, jamais en gris. En bordure, il mesure **3,02:1** sur le fond de carte (passe le 3:1 des limites d'interface, WCAG 2.2, 1.4.11) et **2,78:1** sur le fond de page (ne le passe pas). Ce dernier chiffre est une **dette de cet exemple**, écrite ici au lieu d'être présentée comme une zone sûre : la corriger demanderait une valeur plus foncée, et cette valeur n'existe pas encore dans le tableau.

## 2. Espacements (px, échelle unique)

4, 8, 12, 16, 24, 32. Aucune autre valeur, ni pour les marges, ni pour les gouttières, ni pour les paddings.

**Déclarées hors de l'échelle**, parce qu'un écran n'est pas fait que de padding et qu'une valeur non écrite est une valeur non jugeable : bordure de carte et de liste **1 px**, bordure de champ **2 px**, angle **4 px**, anneau de focus **3 px** avec un décalage de **2 px**, bordure de badge **2 px**, liseré de message **8 px** (valeur de l'échelle, employée comme marque et non comme espacement), largeur de contenu **520 px**, interligne du corps **1,4**, cible tactile minimale **24 x 24 px** (ce que demande la spec, et WCAG 2.5.8). Une valeur de bordure, de focus, de largeur ou de cible hors de cette ligne est une dette, comme une couleur.

## 3. Typographie

- Famille : "Segoe UI", system-ui, sans-serif. Deux maximum, ici une seule.
- Graisses : 400 et 700. Pas de troisième.
- Échelle : 16 px corps, 18 px titres de section, 24 px titre d'écran. Trois tailles.
- Les prix s'affichent à la taille du corps, graisse 700, avec l'unité à côté.

## 4. Composants autorisés

- En-tête d'écran (titre seul)
- Champ de recherche avec label associé
- Ligne de repère (combien de lignes en vente cette semaine)
- Carte de résultat (nom, producteur, catégorie, prix + unité, disponibilité, bouton d'ajout)
- Badge d'état (« Fermé »)
- Bouton standard (button natif)
- Liste (panier)
- Bloc de message (vide / chargement / erreur)

Rien d'autre. Pas de carrousel, pas d'onglets, pas de modale, pas de champ fantaisie.

## 5. Interdits (la plus utile des cinq)

1. Icônes ou images inventées.
2. Information ou action accessibles seulement au survol.
3. Toute couleur, taille ou espacement hors de ce fichier - y compris les valeurs déclarées du § 2.
4. `outline: none` sans remplacement visible du focus.
5. Boutons hors spec : Favoris, Code promo, « Voir plus », et leurs équivalents.
6. `<div onclick>` là où un `<button>` existe.
7. Blanc pur, noir pur, arlequin.
8. Nom de produit coupé ou tronqué par des points de suspension : on passe à la ligne, le nom entier reste lisible.
