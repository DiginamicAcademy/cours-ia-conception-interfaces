# La Graine Claire - exemple complet d'un projet d'écran généré

Ce dossier est un **exemple fil rouge** : un projet d'écran complet, monté comme le cours l'enseigne. La Graine Claire est une boutique de jardin en vente directe (quatre producteurs, commande jusqu'au vendredi, retrait le samedi). Recherche de plantes, panier, quatre producteurs, données d'extrait - un cas d'e-commerce classique, indépendant des ateliers du cours.

Tout est fictif : boutique, producteurs, prix. Les données servent de source unique et vérifiable.

## Dans quel ordre découvrir le dossier

1. `AGENTS.md` - la loi du lieu : une page, cinq rubriques. C'est ce que lit d'abord quiconque touche au projet.
2. `specs/SPEC-recherche.md` puis `specs/DESIGN.md` - la demande d'écran (trois blocs, frontière, valeurs de contrôle, quatre états, « fini ») et la charte (cinq listes). **Les deux ont été écrits avant tout appel à l'outil** ; l'ordre des commits du dépôt le prouve.
3. `specs/donnees/catalogue-extrait.csv` - les données sources : 10 lignes, une sans prix et fermée, une sans catégorie, deux « Menthe » à deux producteurs. Tout ce que l'écran avance se vérifie ici.
4. `prompts/v1.md` - le prompt assemblé (pas rédigé) : les blocs de la spec + la charte entière + une phrase. `v2-une-ligne.md` montre la seule ligne ajoutée entre deux générations, et où elle a migré. `relance.md` donne le format de relance propre à l'écran.
5. `rendus/recherche.html` - l'écran. Double-clic dessus, ou mieux : servi (voir ci-dessous) pour pouvoir lancer Lighthouse.
6. `audits/` - la sortie des capteurs et le modèle de compte rendu « une correction à justifier, pas un rapport à coller ».

## Faire tourner l'écran

- Au plus simple : double-clic sur `rendus/recherche.html`. Tout fonctionne hors ligne.
- Comme en salle : à la racine de ce dossier, `python3 -m http.server 8000`, puis `http://localhost:8000/rendus/recherche.html`. C'est cette adresse qui sert à Lighthouse (Chrome DevTools > Lighthouse), jamais le double-clic.
- Capteur de structure : `npx html-validate@8 rendus/*.html` (version épinglée : la dernière exige Node 22+ ; premier appel : téléchargement, réseau requis).

## Les quatre états, où les voir

Vide : charger la page sans rien taper. Chargement : taper lentement dans le champ (indication + boutons neutralisés pendant le filtrage). Erreur : bouton « Simuler une panne du catalogue », puis « Relancer ». Cas limites : chercher « ail » (ligne fermée, badge, pas d'ajout), chercher « kiwi » (nom long, passe à la ligne), chercher « laurier » (catégorie inconnue).

## Les valeurs de contrôle, où les vérifier

Le pied de page de l'écran liste les contrôles ; le bouton « Rejouer le panier témoin » recompose les 24,80 € (2 hellébore + 1 menthe Val Vert). Pour chaque valeur, la source est le CSV ; pour chaque décision de style, la charte.

## Le refaire vous-même

Copiez le dossier, videz `rendus/` et `audits/`, gardez `specs/` et `AGENTS.md` intacts, régénérez avec votre outil (Google AI Studio mode Build, Stitch, ou un agent de code) à partir de `prompts/v1.md` reconstruit depuis les sources. Comparez, relancez avec le format de `prompts/relance.md`, datez vos captures. C'est l'exercice.

Ce dossier n'est pas un corrigé à remettre : c'est une démonstration de la méthode, sur un contexte qui n'est pas celui de votre atelier. Vos propres écrans se jugent sur votre propre spec.

## Voir dans le cours

- [Écrire une spec d'écran](../../02-ecrire-spec-ecran.md) - les trois blocs, la frontière, les valeurs de contrôle.
- [L'écran par la machine](../../03-ecran-par-la-machine.md) - la charte, le prompt assemblé, « v1 plus une ligne ».
- [États et accessibilité](../../04-etats-et-acces.md) - les quatre états, les six points manuels.
- [Tenez l'écran](../../06-tenez-ecran.md) - la dette immédiate, les deux capteurs, la ligne d'archive.
