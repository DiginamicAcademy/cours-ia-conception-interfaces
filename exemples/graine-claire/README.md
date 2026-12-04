# La Graine Claire - exemple de synthèse : les documents d'un projet d'écran, avant la machine

**Ce dossier s'arrête aux artefacts : rien n'a été envoyé à une machine depuis qu'ils sont écrits.** Il montre à quoi ressemble le travail d'un projet d'écran une fois les documents posés - la fiche de poste, la spec, la charte, les données, le prompt assemblé. Ce qu'une machine en tire, et ce qu'on en vérifie, c'est ton travail, pas celui de l'exemple. Le seul fichier qui vienne d'une machine, `rendus/recherche.html`, est là comme matière d'audit : il est antérieur à ces documents, sa provenance n'est pas établie, et tout ce qu'il affirme sur lui-même reste à vérifier - la section plus bas le dit ligne par ligne.

C'est un **exemple de synthèse**, pas un corrigé et pas un exercice à copier. Tout est fictif : boutique, producteurs, prix. Les données servent de source unique et vérifiable.

## Dans quel ordre découvrir le dossier

1. `AGENTS.md` - la loi du lieu : une page, cinq rubriques. C'est ce que lit d'abord quiconque touche au projet.
2. `specs/SPEC-recherche.md` - la demande d'écran : trois blocs, un croquis, la hiérarchie retenue **et celle qui a été écartée avec sa raison**, la frontière, les valeurs de contrôle, les quatre états, la définition de « fini ».
3. `specs/DESIGN.md` - la charte : cinq listes de valeurs, relu et daté en tête, les couples fond et texte mesurés, ce que l'échelle couvre et ce qu'elle déclare hors échelle, et la dette qu'elle reconnaît.
4. `specs/donnees/catalogue-extrait.csv` - les données sources : dix lignes, une sans prix et fermée, une sans catégorie, deux « Menthe » à deux producteurs. Tout ce que l'écran pourra avancer se vérifie ici, et nulle part ailleurs.
5. `prompts/v1.md` - le prompt **assemblé, pas rédigé** : cinq sections de la spec, la charte entière titre compris, les deux phrases d'encadrement, et en tête ce qu'il ne contient pas et pourquoi. `prompts/v2-une-ligne.md` - la ligne qu'on ajoute entre deux générations, et où elle migre.
6. `controles/fiche-de-controle.md` - la fiche vide : huit sections, les colonnes attendu / obtenu / verdict / type, la ligne « reste à redemander » et celle « ce qui reste non vérifié ».
7. `rendus/recherche.html` - une **sortie d'outil, non relue**, antérieure à ces documents. Voir plus bas.
8. `rendus/etats/` - les quatre états de l'écran de recherche, **un fichier autonome par état**, chacun ouvert directement dans son état, sans ressource distante : `recherche-normal.html`, `recherche-chargement.html`, `recherche-vide.html`, `recherche-erreur.html`. Un `LISEZ-MOI.md` dit ce que montre chaque pièce et pourquoi il en faut une par état : un audit se lance sur un état à la fois, et un état qu'il faut aller chercher d'un clic est un état qu'on peut ne pas voir.

## Ce que ce dossier ne prouve pas

C'est la partie utile de la liste. Un exemple qui prétend avoir vérifié ce qu'il n'a pas vérifié enseigne la mauvaise leçon.

- **Aucune génération n'a été relancée depuis la reprise de ces documents.** Le prompt v1 n'a pas été renvoyé à un outil après réécriture de la spec et de la charte.
- **Aucune revue n'est faite à ta place.** Pas de grille de conformité remplie, pas de compte rendu tout cuit : la fiche de contrôle est vide parce que c'est toi qui la remplis.
- **Aucun capteur n'a été lancé dans cet exemple.** Ni `html-validate`, ni Lighthouse : les commandes existent, elles sont écrites dans `AGENTS.md`, elles ne sont pas revendiquées ici.
- **Aucune capture** : pas de dossier `captures/`, parce qu'une capture que personne n'a prise ne prouve rien.
- **La sortie conservée n'a ni outil ni date.** Le cours demande, devant une production, de répondre « ça sort d'où ? » par une adresse de commit, un outil et une date. Ici, aucune des trois pièces n'est gardée : ce n'est pas un détail de rangement, c'est la trace qui manque, et elle se voit.
- **Les quatre pièces d'état déclarent leur provenance, sauf l'adresse du commit.** Elles sont écrites à la main le 04/12/2026 d'après `rendus/recherche.html`, sans outil de génération : la date et l'absence d'outil de génération sont en tête de chaque fichier. L'adresse du commit ne peut pas y figurer, puisque le commit qui les pose vient après leur écriture. C'est l'écart, il est écrit ici et dans leur `LISEZ-MOI.md`, il ne se comble pas autrement que par un commit dont on recopierait l'adresse à la main après coup.

## `rendus/recherche.html` : une sortie d'outil, non relue, de provenance inconnue

Ce fichier est laissé **tel qu'il est sorti**, sans relecture et sans correction, pour qu'il reste quelque chose à auditer. Un écart s'y voit sans aide - cherche-le dans la liste des résultats avant de lire cette phrase : la spec impose un ordre, cette page ne trie pas. Deux choses de plus y viennent d'en haut, et c'est la meilleure leçon du dossier : la version du prompt qui a produit cette page montait dans la demande les **valeurs de contrôle** et la **définition de « fini »**, et la machine les a posées à l'écran telles quelles - « Contrôles de cet écran », « Ce qui a été inventé hors spec ». C'est exactement ce qu'on ne donne pas à celui qui doit faire l'écran : on lui a donné le corrigé, il l'a affiché. Et une chaîne du squelette de chargement écrit « Chargement de la fiche... », un écran que la Frontière de la spec exclut.

Ce n'est **pas** la sortie du prompt de ce dossier, et le dépôt n'établit pas d'où elle sort : aucun journal d'appel, aucun outil nommé, aucune date. Ce qui est établi, c'est la structure - la page reprend section par section la version du prompt conservée au commit `8363fa1`, la seule hypothèse compatible avec ce qu'elle affiche. Les dix lignes du catalogue, avec leurs prix, leurs unités et leurs dates, ne figurent dans aucune version conservée : celle de `8363fa1` nommait cinq produits, celle d'aujourd'hui deux, et aucune des deux ne porte le fichier de données. Le fichier de données a peut-être été transmis à part ; rien ne permet de l'affirmer, rien ne permet de l'exclure. Tiens ces lignes pour ce qu'elles sont : une sortie d'outil dont la colonne « inventé » de la fiche de contrôle a la charge. Et tout ce que la page dit d'elle-même, ses deux listes comprises, compte pour non vérifié tant que la tienne est vide.

Les données du CSV y sont recopiées en dur dans le script (une copie, datée du 03/12/2026, source : `specs/donnees/catalogue-extrait.csv`) : la page doit s'ouvrir hors ligne, donc elle ne peut pas lire le fichier.

Pour le faire tourner : double-clic sur le fichier, tout fonctionne hors ligne. Les commandes de serveur local et de Lighthouse sont la voie *projet*, pas la voie de salle : elles sont dans `AGENTS.md`.

## Ce que tu en gardes, ce que tu n'empruntes pas

La **forme** se copie : les cinq rubriques de la fiche de poste, les trois blocs de la spec avec son croquis, les cinq listes de la charte avec ses couples mesurés, l'assemblage du prompt, les colonnes de la fiche de contrôle.

Le **contenu** ne se copie pas. N'emprunte pas cette spec pour ton écran : écris la tienne, sur ton contexte, avec tes valeurs de contrôle. Un écran qu'on n'a pas spécifié soi-même ne s'audite pas, il se subit.

## Voir dans le cours

- [Écrire une spec d'écran](../../02-ecrire-spec-ecran.md) - les trois blocs, la frontière, les valeurs de contrôle.
- [L'écran par la machine](../../03-ecran-par-la-machine.md) - la charte, le prompt assemblé, « v1 plus une ligne ».
- [États et accessibilité](../../04-etats-et-acces.md) - les quatre états, les six points manuels.
- [Tenez l'écran](../../06-tenez-ecran.md) - la dette immédiate, les deux capteurs, la ligne d'archive.
