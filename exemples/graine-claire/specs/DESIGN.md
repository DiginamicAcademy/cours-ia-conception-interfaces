# DESIGN.md - Charte de la Graine Claire

Cinq listes. Ce fichier se relit **avant** chaque demande, pas après la déception. Il se réutilise sans y toucher d'un écran à l'autre : le retoucher à chaque écran, c'est organiser soi-même la dérive des styles.

**Relu le 04/12/2026 avant la reprise de cet exemple.** Référence : la carte produit d'une pépinière en vente directe - titre, producteur, catégorie, prix avec son unité, période de disponibilité. La fiche d'extrait de ce dépôt, `specs/donnees/catalogue-extrait.csv`, en tient lieu. Aucune capture de référence n'est jointe à ce dossier : il n'en a pas prise, et il ne le dit pas autrement.

## 1. Couleurs (hexadécimal + rôle)

| Rôle | Valeur | Où |
|---|---|---|
| Action (accent) | #556b2f | boutons, focus |
| Texte courant | #2d2a26 | tout le texte |
| Fond de page | #f6f4ee | page entière |
| Fond de carte / zone | #fffef8 | résultats, panier, messages |
| Erreur / alerte | #a13a2f | état d'erreur, badge « Fermé » |
| Désactivé | #98938a | bouton neutralisé, mention secondaire |

Compte : **une** couleur d'action, **une** couleur d'alerte, **quatre** neutres (texte, fond de page, fond de carte, secondaire). Ce sont les rôles porteurs de sens qu'on compte, pas les nuances : blanc et noir ne sont pas ici deux couleurs de plus, ce sont deux bornes qu'on n'emploie pas.

Une valeur couleur dans le CSS qui n'est pas dans ce tableau est une dette, même « à deux digits près ». Ni blanc pur (#ffffff), ni noir pur (#000000).

**Borne d'emploi du gris secondaire :** #98938a ne sort pas de son rôle non textuel (bordure de champ et de carte, bouton neutralisé). Posé en texte sur le fond de page, il tombe à **2,78:1** - sous le 4,5:1 du texte courant comme sous le 3:1 des limites d'interface. Une mention secondaire s'écrit en #2d2a26, pas en gris.

## 2. Espacements (px, échelle unique)

4, 8, 12, 16, 24, 32. Aucune autre valeur, ni pour les marges, ni pour les gouttières, ni pour les paddings.

**Déclarées hors de l'échelle**, parce qu'un écran n'est pas fait que de padding et qu'une valeur non écrite est une valeur non jugeable : bordure de carte et de liste **1 px**, bordure de champ **2 px**, angle **4 px**, anneau de focus **3 px** avec un décalage de **2 px**, largeur de contenu **520 px**. Une valeur de bordure, de focus ou de largeur hors de cette ligne est une dette, comme une couleur.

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
