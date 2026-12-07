# Syllabus, Concevoir des interfaces avec l'IA : du besoin au prototype

## 1. Fiche signalétique

| | |
|---|---|
| **Intitulé** | Concevoir des interfaces avec l'IA : du besoin au prototype |
| **Titre visé** | RNCP37873, TP - Concepteur développeur d'applications, niveau 6, délivré par le Ministère du Travail et des Solidarités, fiche [France Compétences](https://www.francecompetences.fr/recherche/rncp/37873/) |
| **Bloc revendiqué** | Aucun bloc unique : le cours se place sur la fiche entière et contribue à ses trois blocs de compétences |
| **Durée** | 2 jours, soit 14 heures |
| **Modalité** | Présentiel, distanciel ou mixte |
| **Encadrement** | Formation animée par un formateur ou une formatrice, sur place ou à distance selon le mode retenu |
| **Évaluation** | Un questionnaire à choix multiples (QCM) de 24 items en fin de second jour, la seule note du cours |
| **Version du cours décrite** | v1.21.2 |

## 2. Public visé

Les candidats au titre professionnel Concepteur développeur d'applications (RNCP37873), et eux
seuls. Le cours ne revendique aucun bloc particulier : il se place sur la fiche entière, dont il
travaille les compétences de conception d'interface, de maquettage et de vérification.

Aucune connaissance en design graphique n'est attendue : les deux journées ne forment pas à un
métier graphique, elles forment à **rendre un écran vérifiable**, c'est-à-dire à écrire ce qui doit
être vrai, le faire contrôler, itérer avec des preuves et transmettre en code.

## 3. Prérequis

- **Un compte Google personnel**, ouvert et vérifié la veille. Le centre n'en fournit pas, et
  l'outil de maquettage peut refuser les adresses qui ne sont pas sur gmail.com : un compte
  professionnel rattaché à l'espace d'une entreprise peut ne pas charger l'application.
- **Un poste avec Chrome à jour.** Les fichiers des ateliers s'ouvrent par un double-clic, sans
  installation.
- **Node 22.22 ou plus dans la branche 22, ou 24.8 ou plus dans la branche 24.** Node ne sert qu'à
  trois gestes du chapitre 06 : servir une page en HTTP, lancer les deux capteurs et vérifier la
  structure d'un document. Le premier lancement du serveur HTTP demande un accès réseau.
- **Les bases du HTML et du CSS, les bases de Git et de GitHub.**
- Aucune connaissance en design graphique n'est attendue. Aucune licence payante, rien à acheter :
  deux outils gratuits suffisent, et les capteurs sont déjà dans le navigateur ou tiennent sur une
  ligne de commande.
- **Deux commandes de Git** sont utilisées : la spec part au dépôt avant la production de l'écran,
  au chapitre 02.

## 4. Objectifs pédagogiques et contribution au bloc

### Objectifs pédagogiques

À l'issue du cours, les participants savent :

- **O1.** Rédiger une spec d'écran en trois blocs (surface produit, contexte d'usage, contraintes et
  goût), vérifiable, avec ses critères d'acceptation et une définition de fini.
- **O2.** Piloter un outil de maquettage en surveillant ce qu'on lui donne et ce qu'il en fait : la
  demande, la charte, le fichier de règles de style, la relecture de la sortie et les relances.
- **O3.** Compléter les quatre états d'un écran que personne ne dessine : vide, chargement, erreur,
  cas limites.
- **O4.** Auditer l'accessibilité d'un rendu contre un référentiel nommé et daté, puis mesurer
  l'effet d'une relance.
- **O5.** Relier des écrans en prototype cliquable et lire ce que la navigation révèle.
- **O6.** Récupérer le code produit par l'outil et le relire, sur les composants, les données et les
  états, avant de dire "c'est bon".
- **O7.** Tenir la qualité d'une interface dans le temps avec deux capteurs gratuits, Lighthouse et
  html-validate, et des traces datées.

### Contribution au référentiel RNCP37873

Le cours ne revendique aucun bloc unique : il se place sur la fiche entière. Les compétences qu'il
travaille réellement relèvent de trois blocs.

| Bloc | Compétence travaillée | Ce que le cours en fait |
|---|---|---|
| BC01, Développer une application sécurisée | Développer des interfaces utilisateur | L'écran de *Panier Local* est produit à partir de la spec et de la charte écrites, complété de ses quatre états, audité puis corrigé ; le dossier de code reçu est relu sur ses composants, ses données et ses états. |
| BC01, Développer une application sécurisée | Contribuer à la gestion d'un projet informatique | La spec, le fichier de règles de style, la fiche de contrôle, les relances, les sorties de capteurs et la liste des décisions sont versionnés ; les commits séparent la demande, la sortie de la machine et les corrections. |
| BC02, Concevoir et développer une application sécurisée organisée en couches | Analyser les besoins et maquetter une application | La demande est écrite en trois blocs à partir de la fiche de besoin et de ses contraintes, convertie en croquis et en captures datées ; une charte en valeurs complète la spec et se confronte au rendu ; les écrans sont ensuite reliés en prototype cliquable. |
| BC03, Préparer le déploiement d'une application sécurisée | Préparer et exécuter les plans de tests d'une application | L'audit d'accessibilité se joue en deux passes, sans capteur puis avec, et la relance est remesurée ; Lighthouse et html-validate sont ensuite lancés sur le rendu, et leurs sorties reportées. |

Le RGAA 4.1.2 et WCAG 2.2 ne font pas l'objet d'une sensibilisation séparée : ils sont le
référentiel de mesure des six points d'accessibilité contrôlés au chapitre 04, et celui des
corrections demandées à la machine.

## 5. Programme minuté sur deux journées

Chaque journée va de 09:00 à 12:30 et de 13:30 à 17:00, avec la pause déjeuner de 12:30 à 13:30.
Les durées des chapitres et des ateliers sont celles annoncées dans le cours ; les marges absorbent
ce qui déborde.

### Jour 1, de la spec à l'audit relancé

L'écran : écrire la spec et sa charte, les donner à la machine, auditer ce qui sort, relancer et
mesurer.

| Horaire | Durée | Phase | Ce qui se joue |
|---|---|---|---|
| 09:00 à 09:25 | 25 min | Ouverture et cadre des deux jours | L'écran projeté, le vote "livrable ou pas livrable ?", le livrable des deux jours, les comptes, le QCM annoncé. |
| 09:25 à 09:50 | 25 min | Chapitre 01, Une maquette finie est un risque, et EX-01 | La finition comme risque, ce que la machine remplit en silence, les niveaux de fidélité, les quatre familles de défauts ; EX-01 classe quatre défauts sur un autre écran. |
| 09:50 à 10:05 | 15 min | Pause | |
| 10:05 à 10:55 | 50 min | Chapitre 02, Écrire une spec d'écran, et EX-02 | Le triptyque, les contraintes, l'artefact contre l'adjectif, les critères d'acceptation et la définition de fini, la spec versionnée ; EX-02 écrit la même demande en vague puis en trois blocs et compare les deux rendus. |
| 10:55 à 11:15 | 20 min | Marge | L'atelier qui déborde, les questions du matin. |
| 11:15 à 12:00 | 45 min | Chapitre 03, L'écran par la machine, et EX-03 | Les vérifications avant d'ouvrir l'outil, l'identité visuelle, la charte et le design system, le fichier de règles de style, la relecture en quatre axes et les relances ; EX-03 écrit la charte, produit l'écran, note les divergences et relance. |
| 12:00 à 12:30 | 30 min | Marge et reprise du chapitre 03 | Charte et fichier de règles de style complétés, décompte du compte au tableau, questions. |
| 12:30 à 13:30 | 60 min | Pause déjeuner | |
| 13:30 à 14:40 | 70 min | Chapitre 04, Les états et l'accès, et EX-04 | Les quatre états, pourquoi la machine ne produit que l'état par défaut, les six points d'accessibilité, l'audit en deux passes et la relance remesurée ; EX-04 audite le rendu d'un voisin. |
| 14:40 à 14:55 | 15 min | Pause | |
| 14:55 à 15:15 | 20 min | Retour sur l'audit | Lecture des chiffres, ce que le capteur ne voit pas, ce qui reste à corriger. |
| 15:15 à 15:30 | 15 min | Pause | |
| 15:30 à 16:00 | 30 min | Marge et atelier en autonomie | Finir les quatre états, la relance et les captures datées. |
| 16:00 à 16:20 | 20 min | Clôture du jour 1 | Les traces laissées, ce que le jour 2 vient vérifier. |
| 16:20 à 17:00 | 40 min | Marge et questions | Préparation du jour 2. |

### Jour 2, l'enchaînement, les capteurs, la synthèse

La transmission : le prototype qui devient du code, les capteurs, puis la boucle entière refaite en
autonomie, et le QCM.

| Horaire | Durée | Phase | Ce qui se joue |
|---|---|---|---|
| 09:00 à 09:40 | 40 min | Reprise du jour 1 | Les maquettes rouvertes, les chiffres de l'audit rejoués, l'état du compte de l'outil de code relevé et daté par chacun. |
| 09:40 à 10:25 | 45 min | Chapitre 05, Le prototype qui devient du code, et EX-05 | L'hypothèse, le clic qui relie les écrans, le téléchargement et l'ouverture du dossier, la relecture des composants, des données et des états, le passage à ceux qui coderont ; EX-05 relie trois écrans et relit le dossier. |
| 10:25 à 10:40 | 15 min | Pause | |
| 10:40 à 11:20 | 40 min | Chapitre 06, Tenez l'écran, et EX-06 | Qui surveille l'écran, les deux capteurs et pourquoi eux, le kit, la dette immédiate, les traces ; EX-06 lance les capteurs sur le rendu d'un voisin, rend une correction justifiée et une ligne sur ce qu'aucun capteur n'a vu. |
| 11:20 à 11:50 | 30 min | Marge | Le dossier qu'on n'a pas fini d'ouvrir, questions. |
| 11:50 à 12:30 | 40 min | Préparation d'EX-07 | Relecture de la consigne, du fichier de règles de style et de la fiche *Panier Local*. |
| 12:30 à 13:30 | 60 min | Pause déjeuner | |
| 13:30 à 14:30 | 60 min | EX-07, atelier de synthèse | Un second écran de *Panier Local*, "Ce qui sort cette semaine", mené de bout en bout en binôme, sans être tenu ; la trace est rendue, non notée. |
| 14:30 à 14:45 | 15 min | Pause | |
| 14:45 à 15:15 | 30 min | Débrief d'EX-07 | Points de contrôle projetés, décisions écartées, ce qui reste non vérifié. |
| 15:15 à 15:45 | 30 min | QCM | 24 items, 20 à réponse unique et 4 à réponses multiples, une tentative, sans IA ; la note du cours. |
| 15:45 à 16:00 | 15 min | Pause | |
| 16:00 à 16:10 | 10 min | Retour sur l'accroche | L'écran du jour 1, jugé à nouveau. |
| 16:10 à 17:00 | 50 min | Clôture et marge | Questions, traces, suite du parcours. |

## 6. Méthodes pédagogiques

- **Le cours est conduit** : chaque chapitre est projeté et commenté, puis suivi de son atelier.
- **Un formateur ou une formatrice anime la formation.** En présentiel, il ou elle est sur place ;
  en distanciel ou en mixte, il ou elle peut intervenir à distance.
- **Les ateliers se font individuellement**, chacun sur son poste. Deux ateliers croisés : EX-04
  audite le rendu du voisin, EX-06 le dossier du voisin. On juge plus froidement l'écran qu'on n'a
  pas fait soi-même, et c'est cette froideur que l'audit exige. **EX-07 est le seul atelier en
  binôme**, devant un seul poste.
- **Un débrief après chaque atelier**, en salle ou à distance : ce qui a été vu, ce qui a résisté,
  la formulation de relance qui a le mieux marché.
- **Chaque journée se ferme sur une trace vérifiable**, pas sur un chapitre inachevé : au soir du
  jour 1, une spec, une charte en valeurs, un écran et ses quatre états, un audit et sa relance
  mesurée ; au soir du jour 2, trois écrans reliés, le dossier de code relu, une correction
  justifiée et la trace de l'atelier de synthèse.
- **Les "Vérifiez vos acquis"** en fin de chapitre sont formatifs et jamais notés : ils servent à
  repérer où l'on vacille, pas à faire un sans-faute.

## 7. Moyens

- **Selon le mode retenu, la formation se déroule en présentiel, à distance ou en mixte.** En
  présentiel, la salle offre un poste par apprenant et un projecteur ; à distance, chaque apprenant
  travaille sur son poste avec un navigateur à jour et une connexion ; en mixte, les deux
  dispositifs se combinent.
- **Un formateur ou une formatrice conduit la formation**, sur place ou à distance selon le mode.
- **Deux outils, et un seul changement de logiciel sur les deux jours** : Google Stitch pour passer
  du besoin à la maquette et au prototype cliquable, Google AI Studio en mode Build pour repasser
  du prototype au code. Ils appartiennent au même éditeur.
- **Un kit de capteurs distribué déjà installé** : html-validate en ligne de commande, et
  Lighthouse, déjà présent dans les outils de développement du navigateur. La ligne de commande
  demande Node 22.22 ou plus dans la branche 22, ou 24.8 ou plus dans la branche 24 ; Lighthouse
  fonctionne sans elle, dans le navigateur.
- **Un poste par apprenant** (un seul poste par binôme pour EX-07), un navigateur Chrome à jour, un
  éditeur de texte, un dépôt Git pour les traces.
- **Les supports** : la présentation du cours, les six chapitres, l'annexe A (Vocabulaire, outils et
  ressources), l'annexe B (Panier Local, le sujet d'étude), l'annexe C (Ateliers et environnements),
  les fichiers des ateliers, les pages HTML du cours, le kit de capteurs et le diaporama projeté en
  salle.

## 8. Modalités d'évaluation

**Une seule note : un questionnaire à choix multiples (QCM) de 24 items**, en fin de second jour,
sur 30 minutes.

| | |
|---|---|
| Format | 24 items : 20 à réponse unique, 4 à réponses multiples, répartis en deux parties (11 items de théorie du design web, 13 sur le travail avec l'IA) |
| Couverture | les six chapitres |
| Durée | 30 minutes, en fin de second jour |
| Tentatives | une seule |
| Barème | sur 20, seuil de réussite 0,7, soit 14/20 ; chaque item vaut 1 point, l'outil d'évaluation en ligne ramène les 24 points sur 20 |
| Conditions | individuel, sans IA, sans outil |

Les quatre items à réponses multiples créditent chaque bonne réponse et pénalisent chaque mauvaise,
sans descendre sous zéro pour l'item : chaque bonne réponse vaut un quart de l'item, une mauvaise
réponse retire l'item entier, avec un plancher à zéro. Un participant qui distingue trois des
quatre réponses justes en est crédité de trois quarts de l'item.

**Ce qui n'est pas noté.** Les six ateliers et l'atelier de synthèse EX-07 ne se notent pas : ils se
rendent comme traces de travail. Le livrable de chacun, spec en trois blocs, charte en valeurs,
écran et ses quatre états, rapport d'audit et relance, prototype cliquable, dossier de code, atteste
que le trajet entier de la demande à l'écran vérifié a été fait ; EX-07 rend la trace du binôme, non
notée. Les "Vérifiez vos acquis" de fin de chapitre sont formatifs.

## 9. Accessibilité

L'accessibilité n'est pas un thème ajouté au cours : elle est l'un de ses objets de mesure. Les six
points contrôlés au chapitre 04 (nom accessible, focus visible, ordre de tabulation, contraste,
taille de cible, hiérarchie des titres) sont vérifiés contre le **RGAA 4.1.2** (référentiel
opposable en France, arrêté du 18 décembre 2024, adossé au WCAG 2.1) et contre **WCAG 2.2**
(référentiel international, référence des outils d'audit), chacun cité avec sa version.

Trois situations d'usage sont le sujet d'étude des ateliers, et chacune se traduit en une contrainte
vérifiable sur l'écran :

- une utilisatrice qui travaille à l'agrandissement et se déplace au clavier : recherche, ouverture
  d'un résultat et panier doivent s'atteindre sans reprendre la souris, et le texte agrandi rester
  entier ;
- un utilisateur devant une tablette partagée, sans pointeur ni pavé tactile, souvent les gants aux
  mains : aucune action ne peut dépendre du survol, d'un geste maintenu ou d'un glisser-déposer ;
- une utilisatrice qui travaille par coupures réseau : on doit savoir si l'écran attend encore la
  réponse ou s'il l'a perdue.

La formation peut se dérouler en présentiel, à distance ou en mode mixte. Les supports sont fournis
en texte (Markdown, et PDF pour la projection) ; les schémas sont des images vectorielles
accompagnées de leur description textuelle. En distanciel, les mêmes supports et ateliers sont
accessibles depuis un navigateur à jour ; les aménagements individuels se conviennent avec
l'organisme qui programme la session.

## 10. Ressources

Le cours public est publié à l'adresse
[https://github.com/DiginamicAcademy/cours-ia-conception-interfaces](https://github.com/DiginamicAcademy/cours-ia-conception-interfaces).
Les ressources ci-dessous sont citées par leur titre ; les objectifs renvoyés sont ceux de la
section 4.

### La présentation du cours

**Résumé.** Elle expose la thèse du cours, les objectifs, les prérequis et le tableau des chapitres.

**Portée pédagogique.** Elle sert de contrat commun aux deux journées : elle énonce les objectifs O1
à O7 et situe chaque chapitre dans le parcours qui les travaille.

### Chapitre 01, Une maquette finie est un risque

**Résumé.** Le chapitre montre pourquoi une maquette finie persuade à tort, ce que la machine
remplit en silence quand la demande laisse un blanc, ce que chaque niveau de fidélité permet de
trancher et les quatre familles de défauts que la finition n'efface pas.

**Portée pédagogique.** Il prépare O2 et O6 : avant de piloter un outil et de relire sa sortie, il
faut distinguer la finition de la justesse et nommer ce qui a été décidé sans nous.

### Chapitre 02, Écrire une spec d'écran

**Résumé.** Le chapitre construit la spec en trois blocs (surface produit, contexte d'usage,
contraintes et goût), montre ce qu'une contrainte interdit d'inventer, comment convertir un adjectif
en artefact et comment écrire des critères d'acceptation et une définition de fini ; il termine sur
la spec comme fichier versionné.

**Portée pédagogique.** Il porte O1 et prépare O2 et O6 : la spec est ce contre quoi la sortie de
l'outil se relit, et ce que les commits séparent de la production de la machine.

### Chapitre 03, L'écran par la machine

**Résumé.** Le chapitre vérifie le compte et le service avant de produire, distingue l'identité
visuelle, la charte graphique et le design system, donne à la machine la charte et un fichier de
règles de style, puis relit la sortie en quatre axes et conduit des relances avec des preuves
datées.

**Portée pédagogique.** Il porte O2, avec O1 en appui : c'est le chapitre où la demande devient un
document de référence, où la charte devient une pièce de la demande et où une relance se juge sur
ce qui a bougé.

### Chapitre 04, Les états et l'accès

**Résumé.** Le chapitre traite les quatre états d'un écran, explique pourquoi la machine ne produit
que l'état par défaut, fixe six points d'accessibilité mesurables contre le RGAA 4.1.2 et WCAG 2.2,
conduit un premier audit, nomme ses angles morts et mesure l'effet d'une relance.

**Portée pédagogique.** Il porte O3 et O4, et prépare O7 : les états et l'audit sont les objets que
les capteurs du chapitre 06 reprendront.

### Chapitre 05, Le prototype qui devient du code

**Résumé.** Le chapitre fait d'un prototype une hypothèse, relie les écrans, récupère et ouvre le
dossier de code, le relit sur les composants, les données et les états, et prépare le passage à ceux
qui coderont.

**Portée pédagogique.** Il porte O5 et O6 : le clic révèle ce que l'écran seul cachait, et la
relecture du dossier est le dernier contrôle avant de dire "c'est bon".

### Chapitre 06, Tenez l'écran

**Résumé.** Le chapitre installe la surveillance de l'écran avec deux capteurs, Lighthouse et
html-validate, nomme la dette immédiate d'une interface produite par une machine, sépare dans
l'historique ce qui vient de la machine de ce qui vient de l'auteur et fait refaire la boucle
entière en binôme.

**Portée pédagogique.** Il porte O7, consolide O4 et O6, et sert de synthèse à O1 à O6.

### Les ateliers

Les six premiers ateliers se font individuellement ; EX-07 est le seul en binôme.

#### EX-01, Quatre défauts, quatre familles

**Résumé.** Classer quatre défauts, un par famille, sur un écran différent de celui de l'ouverture,
en désignant l'endroit et ce que le défaut empêche.

**Portée pédagogique.** O2 : apprendre à voir ce qui a été décidé sans nous avant de demander une
production.

#### EX-02, La même demande, deux fois

**Résumé.** Écrire la même demande en une ligne vague puis en trois blocs, et comparer les deux
rendus ligne par ligne.

**Portée pédagogique.** O1 et O2 : la spec se juge à ce qu'elle empêche la machine d'inventer.

#### EX-03, Écrire la charte, produire, vérifier, relancer

**Résumé.** Écrire la charte, produire l'écran avec la spec et la charte, noter les divergences
(tenu, approché, ignoré) et relancer avec le complément.

**Portée pédagogique.** O1 et O2 : la charte devient une pièce de la demande, et la relance se juge
sur ce qui a bougé.

#### EX-04, Auditer en deux passes

**Résumé.** Auditer le rendu d'un voisin en deux passes, sans capteur puis avec, écrire une relance
item par item et remesurer.

**Portée pédagogique.** O3 et O4 : les quatre états et les six points d'accessibilité deviennent une
liste de défauts mesurés, puis un écart entre deux passes.

#### EX-05, Trois écrans, un dossier, une relecture

**Résumé.** Relier trois écrans, télécharger le dossier de code, l'ouvrir en local et le commenter
sur les composants, les données et les états.

**Portée pédagogique.** O5 et O6 : la navigation et la lecture du dossier donnent les questions que
l'écran seul ne posait pas.

#### EX-06, Deux capteurs, une correction

**Résumé.** Lancer Lighthouse et html-validate sur le rendu d'un voisin, rendre une seule correction
justifiée et une ligne sur ce qu'aucun capteur n'a vu.

**Portée pédagogique.** O7 et O4 : les capteurs produisent un verdict rejouable, et la correction
justifiée apprend à choisir ce qui compte pour la personne devant l'écran.

#### EX-07, Un écran neuf, de la spec à la trace

**Résumé.** Refaire la boucle entière en binôme sur un second écran de *Panier Local*, "Ce qui sort
cette semaine", de la spec aux capteurs et aux commits, sans être tenu ; la trace est rendue, non
notée.

**Portée pédagogique.** Synthèse de O1 à O7, sauf O5 (l'atelier ne relie pas les écrans) : chaque
geste des deux journées est refait sans consigne découpée, et la trace rend compte de ce qui a été
décidé, écarté et laissé non vérifié.

### Les annexes

#### Annexe A, Vocabulaire, outils et ressources

**Résumé.** Vocabulaire et acronymes, fiches des deux outils, pack accessibilité et grille de
relecture d'un écran en quatre axes.

**Portée pédagogique.** Soutient O2, O4 et O6 : elle donne les mots communs pour relire une sortie,
conduire un audit et nommer ce qui manque.

#### Annexe B, Panier Local, le sujet d'étude

**Résumé.** La fiche *Panier Local* : l'affaire, trois utilisateurs et leurs contraintes, l'écran à
concevoir, les données disponibles, les contraintes et le livrable avec ses critères de fini.

**Portée pédagogique.** Matière de O1 à O4 et de O7 : chaque contrainte d'usage se traduit en une
affirmation vérifiable sur l'écran, et les données disent ce qu'il est interdit d'inventer.

#### Annexe C, Ateliers et environnements

**Résumé.** Les fichiers des ateliers, les trois écrans à confronter, le capteur d'écran et le
dossier à examiner, avec ce que chacun ne juge pas.

**Portée pédagogique.** Soutient O2, O4 et O7 : elle rend les ateliers jouables sans installation
et rappelle la portée de chaque capteur.

### Le diaporama

**Résumé.** Le diaporama projeté en salle suit les six chapitres et leurs ateliers.

**Portée pédagogique.** Il soutient la conduite du cours et les débriefs ; il ne remplace ni les
chapitres ni les ateliers.

### Les référentiels d'accessibilité

**Résumé.** Le RGAA 4.1.2, publié par la DINUM avec sa méthode de test critère par critère, et
WCAG 2.2, avec sa vue filtrable. Une v5 du RGAA est en rédaction, avec une publication annoncée
pour fin 2026.

**Portée pédagogique.** O4 : les six points d'accessibilité se mesurent contre ces référentiels
nommés et datés, jamais contre un goût.

- RGAA 4.1.2 : [accessibilite.numerique.gouv.fr](https://accessibilite.numerique.gouv.fr/) et
  [accessibilite.numerique.gouv.fr/methode/criteres-et-tests/](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
- WCAG 2.2 : [w3.org/TR/WCAG22/](https://www.w3.org/TR/WCAG22/) et sa vue filtrable
  [w3.org/WAI/WCAG22/quickref/](https://www.w3.org/WAI/WCAG22/quickref/)

## 11. Mise à jour

- Dernière mise à jour : **7 décembre 2026**.
- Version du cours : **v1.21.2**.
- Référentiel RNCP consulté le **7 décembre 2026** : fiche
  [RNCP37873](https://www.francecompetences.fr/recherche/rncp/37873/).
