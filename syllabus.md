# Syllabus — Concevoir des interfaces avec l'IA : du besoin au prototype

## 1. Fiche signalétique

| | |
|---|---|
| **Intitulé** | Concevoir des interfaces avec l'IA : du besoin au prototype |
| **Titre visé** | RNCP37873 — TP Concepteur développeur d'applications (CDA), fiche [francecompetences.fr/recherche/rncp/37873](https://www.francecompetences.fr/recherche/rncp/37873/) |
| **Bloc revendiqué** | Aucun bloc unique : le cours se place sur la fiche entière, et contribue à ses trois blocs de compétences |
| **Durée** | 2 jours, soit 14 heures |
| **Modalité** | Présentiel, conduit par un formateur ; ateliers individuels, atelier de synthèse en binôme |
| **Évaluation** | Un QCM de 15 items en fin de second jour — la seule note du cours |
| **Version du cours décrite** | v1.21.0 |

## 2. Public visé

Les candidats au titre professionnel **TP Concepteur développeur d'applications (RNCP37873)**, et eux
seuls. Le cours ne revendique aucun bloc particulier : il se place sur la fiche entière, dont il
travaille les compétences de conception d'interface, de maquettage et de vérification.

Aucune connaissance en design graphique n'est attendue : les deux journées ne forment pas à un
métier graphique, elles forment à **rendre un écran vérifiable** — écrire ce qui doit être vrai, le
faire contrôler par la machine, itérer avec des preuves, transmettre en code.

## 3. Prérequis

- **Un compte Google personnel**, ouvert et vérifié la veille. Le centre n'en fournit pas, et
  l'outil de maquettage peut refuser les adresses qui ne sont pas sur `gmail.com` : un compte
  professionnel rattaché à l'espace d'une entreprise peut ne pas charger l'application.
- **Un poste avec Chrome, à jour.** Rien à installer en salle : les ateliers s'ouvrent par un
  double-clic. Le kit de capteurs du chapitre 06 est distribué déjà installé ; sa voie en ligne de
  commande exige Node 22.22 ou plus dans la branche 22, ou 24.8 ou plus dans la branche 24, et
  `kit-capteurs/CAPTEURS.md` dit ce qu'elle entraîne avec elle. Ce n'est jamais un prérequis de la
  salle : Lighthouse fonctionne dans le navigateur, et les ateliers s'ouvrent sans ligne de commande.
- **Bases du HTML et du CSS**, bases de **Git et de GitHub**.

Aucun logiciel à installer en salle, aucune licence payante : deux outils gratuits suffisent, et les
capteurs du second jour tiennent dans le navigateur ou sur une ligne de commande.

## 4. Objectifs pédagogiques et contribution au bloc

### Objectifs pédagogiques

À l'issue du cours, les participants savent :

- rédiger une spec d'écran en trois blocs — surface produit, contexte d'usage, contraintes et goût —
  et la rendre vérifiable ;
- distinguer l'identité visuelle, la charte graphique et le design system, écrire la charte en cinq
  listes de valeurs — couleurs, tailles, espacements, composants, interdits —, la joindre à la
  demande et confronter le rendu à ce qu'elle fixe, décision par décision ;
- partir du `DESIGN.md` exporté par l'outil quand il en propose un, et remplacer ses valeurs par les
  siennes plutôt que de réécrire le fichier depuis zéro ;
- piloter un outil de génération d'écrans en surveillant ce qu'on lui donne et ce qu'il en fait ;
- compléter les quatre états d'un écran que personne ne dessine : vide, chargement, erreur, cas
  limites ;
- auditer l'accessibilité d'un rendu contre un référentiel nommé et daté, puis mesurer l'effet d'une
  relance ;
- relier des écrans en prototype cliquable, récupérer le code généré et le relire avant de dire
  « c'est bon » ;
- tenir la qualité d'une interface dans le temps avec deux capteurs gratuits.

### Contribution au référentiel RNCP37873

Compétences du référentiel que le cours travaille réellement :

| Bloc | Compétence travaillée | Ce que le cours en fait |
|---|---|---|
| BC01 — Développer une application sécurisée | Développer des interfaces utilisateur | L'écran de *Panier Local* est produit à partir de la spec et de la charte écrite, complété de ses quatre états, audité puis corrigé ; le dossier de code généré est relu sur ses composants, ses données et ses états. |
| BC01 — Développer une application sécurisée | Contribuer à la gestion d'un projet informatique | La spec, le `DESIGN.md`, la fiche de contrôle, les relances, les sorties de capteurs et la liste des décisions sont versionnés ; les commits séparent la demande, la sortie de la machine et les corrections. |
| BC02 — Concevoir et développer une application sécurisée organisée en couches | Analyser les besoins et maquetter une application | La demande est écrite en trois blocs à partir d'une fiche de besoin et de ses contraintes, convertie en croquis et en captures datées ; une charte en valeurs, distincte du design system que l'outil applique déjà, la complète et se confronte au rendu — au besoin à partir du `DESIGN.md` exporté ; les écrans sont ensuite reliés en prototype cliquable. |
| BC03 — Préparer le déploiement d'une application sécurisée | Préparer et exécuter les plans de tests d'une application | L'audit d'accessibilité se joue en deux passes — sans capteur, puis avec — et la relance est re-mesurée ; deux capteurs, Lighthouse et html-validate, sont ensuite lancés sur le rendu, et leurs sorties reportées. |

Le RGAA 4.1.2 et WCAG 2.2 ne font pas l'objet d'une sensibilisation séparée : ils sont le
référentiel de mesure des six points d'accessibilité contrôlés au chapitre 04, et celui des
corrections demandées à la machine.

## 5. Programme minuté sur deux journées

Journée de référence : 09:00-12:30 et 13:30-17:00. Les durées des chapitres sont celles des
documents ; en salle, les ateliers se jouent et prennent le créneau indiqué.

### Jour 1 — de la spec à l'audit relancé

L'écran : écrire la spec et sa charte, les donner à la machine, auditer ce qui sort, relancer et
mesurer.

| Créneau | Durée | Ce qui se joue |
|---|---|---|
| 09:00 | 25 min | Ouverture et cadre des deux jours : un écran projeté, le vote « livrable ou pas livrable ? », le livrable des deux journées, les comptes, le QCM annoncé |
| 09:25 | 30 min | **Chapitre 01 — Une maquette finie est un risque** (25 min au document, EX-01 compris) : la finition comme risque, quatre défauts classés en quatre familles |
| 09:55 | 15 min | Pause |
| 10:10 | 50 min | **Chapitre 02 — Écrire une spec d'écran** (50 min au document, EX-02 compris) : le triptyque, la même demande écrite deux fois, la grille de comparaison remplie |
| 11:00 | 15 min | Marge — l'atelier qui déborde, les questions du matin |
| 11:15 | 30 min | **Chapitre 03 — L'écran par la machine** (45 min au document, EX-03 compris, EX-03 joué l'après-midi) : les vérifications avant d'ouvrir l'outil, puis l'identité, la charte et le design system — ce que chacun fixe et ce qui les sépare ; le logo, les couleurs, la police |
| 11:45 | 15 min | Pause |
| 12:00 | 30 min | **Chapitre 03, suite** : les espacements et la grille, ce que la charte ne dit pas, les cinq listes qu'une machine peut recevoir, `DESIGN.md` et le thème que Stitch applique à toutes ses pages puis exporte ; la grille en quatre axes et la relance en quatre morceaux, qui sert à écrire la ligne ajoutée au prompt ; budget et décompte du compte posés au tableau |
| 12:30 | 60 min | Méridienne |
| 13:30 | 30 min | **EX-03 joué, en quatre étapes** : la charte en cinq listes de valeurs dans `specs/DESIGN.md` (10 min), en partant de l'export `DESIGN.md` quand l'outil en propose un et en remplaçant ses valeurs ; la demande d'EX-02 reprise telle quelle avec la charte entière et une phrase, puis la génération (6 min) ; la vérification des divergences, une ligne par décision, avec un verdict — tenu, approché, ignoré — et un type — contenu manquant, style non tenu, invention — qui dit où va la correction : la spec, la charte ou l'interdit (5 min) ; le prompt complété d'une seule ligne et la relance, avec les deux captures datées `-divergences-v1` puis `-v2` (4 min) ; débrief (5 min) |
| 14:00 | 15 min | Marge — la charte qui déborde, les questions de l'après-midi |
| 14:15 | 15 min | Pause |
| 14:30 | 35 min | **Chapitre 04 — Les états et l'accès** (70 min au document, EX-04 compris, suite l'après-midi) : les quatre états, pourquoi la machine ne produit que l'état par défaut, les six points d'accessibilité qui se mesurent |
| 15:05 | 10 min | Pause |
| 15:15 | 55 min | **EX-04 joué, les deux passes** : audit croisé sans capteur puis avec capteur, la relance rédigée item par item, la re-mesure et l'écart reporté |
| 16:10 | 10 min | Marge |
| 16:20 | 20 min | Chapitre 04, § V, et points clés : la relance change le résultat ; un rapport vert n'est pas un écran accessible |
| 16:40 | 20 min | Clôture du jour 1 : la trace laissée, ce que le lendemain vient vérifier |

### Jour 2 — l'enchaînement, les capteurs, la synthèse

La transmission : le prototype qui devient du code, les capteurs, puis la boucle entière refaite en
autonomie, et le QCM.

| Créneau | Durée | Ce qui se joue |
|---|---|---|
| 09:00 | 40 min | Reprise du jour 1 : les maquettes rouvertes, les chiffres de l'audit rejoués, le quota AI Studio relevé et daté par chacun |
| 09:40 | 35 min | **Chapitre 05 — Le prototype qui devient du code** (45 min au document, EX-05 compris) : l'hypothèse, le clic qui relie les écrans, la table des huit signes du code généré, les trois questions à poser au dossier |
| 10:15 | 15 min | Pause |
| 10:30 | 55 min | **EX-05 joué** : trois écrans reliés dans les deux sens et une fois au clavier, le `.zip` téléchargé, le dossier ouvert en local et relu ligne à ligne |
| 11:25 | 15 min | Marge — le dossier qu'on n'a pas fini d'ouvrir |
| 11:40 | 35 min | **Chapitre 06 — Tenez l'écran** (40 min au document, EX-06 compris, suite l'après-midi) : qui surveille l'écran, les deux capteurs et pourquoi eux, le kit de capteurs déjà installé |
| 12:15 | 15 min | Pause |
| 12:30 | 60 min | Méridienne |
| 13:30 | 45 min | **EX-06 joué** : les deux capteurs sur le rendu du voisin, une seule correction justifiée, et une ligne sur ce qu'aucun capteur n'a vu |
| 14:15 | 15 min | Pause |
| 14:30 | 30 min | Fin du chapitre 06 : la dette immédiate d'une interface générée, déclarer l'usage et tenir les traces, et si l'outil disparaît |
| 15:00 | 60 min | **EX-07 — atelier de synthèse** : un second écran de *Panier Local*, « Ce qui sort cette semaine », mené de bout en bout en binôme, sans être tenu ; rendu comme trace, non noté |
| 16:00 | 10 min | Pause |
| 16:10 | 10 min | Marge |
| 16:20 | 30 min | **QCM** : 15 items, une tentative, sans IA — la note du cours |
| 16:50 | 10 min | Retour sur l'accroche : l'écran du jour 1, jugé à nouveau |

## 6. Méthodes pédagogiques

- **Le cours est conduit** : chaque chapitre est projeté et commenté, puis suivi de son atelier.
- **Les ateliers se font individuellement**, chacun sur son poste. Deux ateliers croisés : EX-04
  audite la maquette du voisin, EX-06 son rendu. On juge plus froidement l'écran qu'on n'a pas fait
  soi-même, et c'est cette froideur que l'audit exige. **EX-07 est le seul atelier en binôme**,
  devant un seul poste.
- **Un débrief après chaque atelier**, en salle ou avec le voisin d'à côté : ce qui a été vu, ce qui a
  résisté, la formulation de relance qui a le mieux marché.
- **Chaque journée se ferme sur une trace vérifiable**, pas sur un chapitre inachevé : au soir du
  jour 1 une spec, une charte en cinq listes, un écran et ses quatre états, un audit et sa relance
  mesurée ; au soir du jour 2 trois écrans reliés, le dossier de code relu, une correction
  justifiée et la trace de l'atelier de synthèse.
- **Les « Vérifiez vos acquis »** en fin de chapitre sont formatifs et jamais notés : ils servent à
  repérer où l'on vacille, pas à faire un sans-faute.

## 7. Moyens

- **Deux outils, et un seul changement de logiciel sur les deux jours** : Google Stitch pour passer
  du besoin à la maquette et au prototype cliquable, Google AI Studio en mode Build pour repasser du
  prototype au code. Ils appartiennent au même éditeur.
- **Un kit de capteurs distribué déjà installé** : `html-validate` en ligne de commande, et
  Lighthouse, déjà présent dans les outils de développement du navigateur. Rien ne se télécharge en
  salle, et une barrière payante se remplace, elle ne se contourne pas.
- **Un poste par apprenant** (un seul poste par binôme pour EX-07), un navigateur Chrome à jour, un
  éditeur de texte, un dépôt Git pour les traces.
- **Les supports** : le Readme du cours, les six chapitres, l'annexe A (vocabulaire, outils et
  ressources), l'annexe B (le sujet d'étude *Panier Local*, ses données et ses contraintes),
  l'annexe C (ateliers et environnements), le dossier `assets/ateliers/`, les pages HTML de
  `assets/html/` et le dossier `kit-capteurs/`.

## 8. Modalités d'évaluation

**Une seule note : un QCM de 15 items**, en fin de second jour, sur 30 minutes.

| | |
|---|---|
| Format | 15 items — 12 à réponse unique, 3 à réponses multiples |
| Couverture | les six chapitres |
| Tentatives | une seule |
| Barème | sur 15, seuil de réussite 0,7, soit 10,5/15 |
| Conditions | individuel, sans IA |
| Outils | aucun |

Les trois items à réponses multiples créditent chaque bonne réponse et pénalisent chaque mauvaise,
sans descendre sous zéro pour l'item : un participant qui distingue trois des quatre états en est
crédité de trois.

**Ce qui n'est pas noté.** Les six ateliers et l'atelier de synthèse EX-07 ne se notent pas : ils se
rendent comme traces de travail. Le livrable de chacun — spec en trois blocs, charte en cinq listes,
écran et ses quatre états, rapport d'audit et relance, prototype cliquable, dossier de code —
atteste que le trajet entier de la demande à l'écran vérifié a été fait ; EX-07 rend la trace du
binôme, non notée. Les « Vérifiez vos acquis » de fin de chapitre sont formatifs.

## 9. Accessibilité

L'accessibilité n'est pas un thème ajouté au cours : elle est l'un de ses objets de mesure. Les six
points contrôlés au chapitre 04 — nom accessible, focus visible, ordre de tabulation, contraste,
taille de cible, hiérarchie des titres — sont vérifiés contre le **RGAA 4.1.2** (référentiel
opposable en France, arrêté du 18 décembre 2024, adossé au WCAG 2.1) et contre **WCAG 2.2**
(référentiel international, référence des outils d'audit), chacun cité avec sa version.

Trois situations de handicap sont le sujet d'étude des ateliers, et chacune se traduit en une
contrainte vérifiable sur l'écran :

- une utilisatrice qui travaille à l'agrandissement et se déplace au clavier : recherche, ouverture
  d'un résultat et panier doivent s'atteindre sans reprendre la souris, et le texte agrandi rester
  entier ;
- un utilisateur devant une tablette partagée, sans pointeur ni pavé tactile, souvent les gants aux
  mains : aucune action ne peut dépendre du survol, d'un geste maintenu ou d'un glisser-déposer ;
- une utilisatrice qui travaille par coupures réseau : on doit savoir si l'écran attend encore la
  réponse ou s'il l'a perdue.

Les supports sont fournis en texte (Markdown, et PDF pour la projection) ; les schémas sont des
images vectorielles accompagnées de leur description textuelle. Les aménagements individuels se
conviennent avec l'organisme qui programme la session.

## 10. Ressources

**Le cours** — dépôt public : [github.com/DiginamicAcademy/cours-ia-conception-interfaces](https://github.com/DiginamicAcademy/cours-ia-conception-interfaces)

| Ressource | Contenu |
|---|---|
| `Readme.md` | la thèse du cours, les objectifs, les prérequis, le tableau des chapitres |
| `01` à `06` | les six chapitres, chacun avec ses ateliers et leurs corrections dépliables |
| `A-Vocabulaire-outils-et-ressources.md` | tout le vocabulaire du cours, les fiches des deux outils, le pack accessibilité, la relecture d'un écran en quatre axes |
| `B-Persona-Panier-Local.md` | le sujet d'étude : l'affaire, ses trois utilisateurs, les données disponibles, les huit contraintes, le livrable et ses critères de fini |
| `C-Ateliers-et-environnements.md` | les fichiers des ateliers, les trois écrans à confronter, le capteur d'écran et le dossier à examiner |
| `assets/ateliers/` | les écrans, le capteur d'écran et le dossier à examiner, à ouvrir par un double-clic |
| `assets/html/` | les pages HTML du cours : l'écran de panier montré en salle et la démonstration des grilles responsive |
| `kit-capteurs/` | les deux capteurs, déjà installés : `npm run valider`, `npm run servir` |
| `slides.md` | le deck projeté en salle |

**Les référentiels**

- RGAA 4.1.2, publié par la DINUM avec sa méthode de test critère par critère :
  [accessibilite.numerique.gouv.fr](https://accessibilite.numerique.gouv.fr/) et
  [accessibilite.numerique.gouv.fr/methode/criteres-et-tests/](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
- WCAG 2.2 : [w3.org/TR/WCAG22/](https://www.w3.org/TR/WCAG22/) et sa vue filtrable
  [w3.org/WAI/WCAG22/quickref/](https://www.w3.org/WAI/WCAG22/quickref/)
- La **v5 du RGAA est en rédaction**, publication annoncée pour fin 2026 : on audite avec la version
  en vigueur, on la nomme et on la date.

## 11. Mise à jour

Ce syllabus décrit la **version v1.21.0** du cours *Concevoir des interfaces avec l'IA : du besoin au
prototype*, et suit ses versions publiées : il est régénéré à chacune d'elles, à partir de la
déclaration du cours (`config.yaml`), du contenu du dépôt public et des compétences retenues au
référentiel RNCP37873.

- Dernière mise à jour : **4 décembre 2026**.
- Le programme du jour 1 suit EX-03 en quatre étapes : écrire la charte en cinq listes de valeurs —
  en partant de l'export `DESIGN.md` quand l'outil en propose un —, reprendre le prompt d'EX-02 et
  générer, vérifier les divergences et leur type, puis compléter le prompt du bon côté — spec,
  charte ou interdit — et relancer, avec deux captures datées.
- Le chapitre 03 distingue l'identité visuelle, la charte graphique et le design system ; il
  documente le thème qu'un projet Stitch applique à toutes ses pages et son export en `DESIGN.md`,
  sources citées et datées dans le chapitre.
- Fiche RNCP37873 relevée sur francecompetences.fr le **3 décembre 2026**.
- Les libellés d'interface des deux outils, les quotas des offres gratuites et les noms de modes ne
  sont volontairement pas recopiés ici : ils bougent plus vite qu'un support écrit. Ce qui est daté
  et vérifiable, ce sont les gestes.
