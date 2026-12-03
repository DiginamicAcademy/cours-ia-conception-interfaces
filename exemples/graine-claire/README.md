# La Graine Claire - exemple de synthèse : les documents d'un projet d'écran, avant la machine

**Ce dossier s'arrête au moment où les artefacts sont écrits, juste avant l'appel à l'outil.** Il montre à quoi ressemble le travail d'un projet d'écran une fois les documents posés : la fiche de poste, la spec, la charte, les données, le prompt assemblé. Ce qu'une machine en tire, et ce qu'on en vérifie, c'est ton travail, pas celui de l'exemple.

C'est un **exemple de synthèse**, pas un corrigé et pas un exercice à copier. Tout est fictif : boutique, producteurs, prix. Les données servent de source unique et vérifiable.

## Dans quel ordre découvrir le dossier

1. `AGENTS.md` - la loi du lieu : une page, cinq rubriques. C'est ce que lit d'abord quiconque touche au projet.
2. `specs/SPEC-recherche.md` - la demande d'écran : trois blocs, un croquis, la hiérarchie retenue **et celle qui a été écartée avec sa raison**, la frontière, les valeurs de contrôle, les quatre états, la définition de « fini ».
3. `specs/DESIGN.md` - la charte : cinq listes de valeurs, relu et daté en tête, avec ce que l'échelle couvre et ce qu'elle déclare hors échelle.
4. `specs/donnees/catalogue-extrait.csv` - les données sources : 10 lignes, une sans prix et fermée, une sans catégorie, deux « Menthe » à deux producteurs. Tout ce que l'écran pourra avancer se vérifie ici, et nulle part ailleurs.
5. `prompts/v1.md` - le prompt **assemblé, pas rédigé** : les blocs de la spec, la charte entière, une phrase. `prompts/v2-une-ligne.md` - la ligne qu'on ajoute entre deux générations, et où elle migre.
6. `controles/fiche-de-controle.md` - la fiche vide, avec ses colonnes verdict, type de divergence, preuve, et la ligne « ce qui reste non vérifié ».
7. `rendus/recherche.html` - une **sortie d'outil, non relue**. Voir plus bas.

## Ce que ce dossier ne prouve pas

C'est la partie utile de la liste. Un exemple qui prétend avoir vérifié ce qu'il n'a pas vérifié enseigne la mauvaise leçon.

- **Aucune génération n'a été relancée depuis la reprise de ces documents.** Le prompt v1 n'a pas été renvoyé à un outil après réécriture de la spec et de la charte.
- **Aucune revue n'est faite à ta place.** Pas de grille de conformité remplie, pas de compte rendu tout cuit : la fiche de contrôle est vide parce que c'est toi qui la remplis.
- **Aucun capteur n'a été lancé dans cet exemple.** Ni `html-validate`, ni Lighthouse : les commandes existent, elles sont écrites dans `AGENTS.md`, elles ne sont pas revendiquées ici.
- **Aucune capture** : pas de dossier `captures/`, parce qu'une capture que personne n'a prise ne prouve rien.

## `rendus/recherche.html` : une sortie d'outil, non relue

Ce fichier est laissé **tel qu'il est sorti**, sans relecture et sans correction, pour qu'il reste quelque chose à auditer. Il contient au moins un écart avec la spec - cherche-le dans la liste des résultats avant de lire cette phrase : la spec impose un ordre, cette page n'en applique aucun. Elle affiche aussi deux sections que la spec ne demande pas, et le nom d'un écran que la frontière exclut.

Les données du CSV y sont recopiées en dur dans le script (une copie, datée du 03/12/2026, source : `specs/donnees/catalogue-extrait.csv`) : la page doit s'ouvrir hors ligne, donc elle ne peut pas lire le fichier.

Pour le faire tourner : double-clic sur le fichier, tout fonctionne hors ligne. Les commandes de serveur local et de Lighthouse sont la voie *projet*, pas la voie de salle : elles sont dans `AGENTS.md`.

## Ce que tu en gardes, ce que tu n'empruntes pas

La **forme** se copie : les cinq rubriques de la fiche de poste, les trois blocs de la spec avec son croquis, les cinq listes de la charte, l'assemblage du prompt, les colonnes de la fiche de contrôle.

Le **contenu** ne se copie pas. N'emprunte pas cette spec pour ton écran : écris la tienne, sur ton contexte, avec tes valeurs de contrôle. Un écran qu'on n'a pas spécifié soi-même ne s'audite pas, il se subit.

## Voir dans le cours

- [Écrire une spec d'écran](../../02-ecrire-spec-ecran.md) - les trois blocs, la frontière, les valeurs de contrôle.
- [L'écran par la machine](../../03-ecran-par-la-machine.md) - la charte, le prompt assemblé, « v1 plus une ligne ».
- [États et accessibilité](../../04-etats-et-acces.md) - les quatre états, les six points manuels.
- [Tenez l'écran](../../06-tenez-ecran.md) - la dette immédiate, les deux capteurs, la ligne d'archive.
