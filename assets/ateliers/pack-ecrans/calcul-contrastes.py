#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""calcul-contrastes.py - calculette d'audit du pack "Panier Local".

Utilité du formateur (pièce annexe, pas une pièce de l'atelier) : elle recalcule,
sans navigateur, les valeurs recopiées dans ce script depuis REGISTRE.md. Elle ne
lit aucun fichier HTML : si le CSS ou le JS d'un écran bouge, c'est à la main qu'il
faut recopier les valeurs ici. Seule la boucle des contrastes compare le calcul au
registre et peut signaler une dérive ; les cotes, les montants et le data URI sont
imprimés sans comparaison.

  * les contrastes : formule WCAG 2.x (SC 1.4.3), recalculée et comparée ;
  * les tailles de cible : les cotes recopiées depuis le CSS des trois fichiers ;
  * les montants : émulation des DEUX écritures JavaScript du pack, scénario par
    scénario, arrondi de Math.round compris (Python arrondit au pair, JS arrondit
    à 0,5 supérieur - la différence est piège, elle est neutralisée ici) ;
  * le data URI du logo, recalculé depuis le SVG recopié ci-dessous.

Formule WCAG (SC 1.4.3) :
  luminance relative L = 0,2126*R + 0,7152*G + 0,0722*B
  canal linéaire : c <= 0,04045 alors c/12,92
                   sinon ((c + 0,055) / 1,055) ** 2,4   (c = valeur/255)
  contraste = (L_clair + 0,05) / (L_sombre + 0,05)

Seuils appliqués (vérifiés le 03/12/2026 sur les pages "Understanding" W3C) :
  texte normal   >= 4,5:1 (AA) ; texte grand >= 3,0:1 (AA)
  "grand"      >= 18 pt (24 px), ou >= 14 pt en gras (18,66 px)
  cibles         >= 24x24 px CSS (SC 2.5.8, AA) ; >= 44x44 px (SC 2.5.5, AAA)
  exception 1.4.3 : texte d'un composant d'interface inactif ou purement
  décoratif = pas d'exigence ; au seuil, pas d'arrondi (4,499:1 échoue).

Usage : python3 calcul-contrastes.py
Sortie : contrastes, cotes de cible, montants par scénario, data URI du logo.
Code de sortie 1 si un contraste recopié dérive par rapport au calcul ; les cotes,
les montants et le data URI sont imprimés sans comparaison (ils ne peuvent donc pas
faire échouer le script).
"""

import base64
import math

# --- Paires réellement codées dans les trois fichiers -----------------------
# (fichier, endroit, premier plan, fond, taille px, gras, catégorie, attendu)
# Les paires marquées "brut" existent à l'identique dans les trois fichiers
# sauf indication contraire ; le registre le rappelle.
Paires = [
    # panier-brut.html - les quatre contrastes délibérés
    ("brut",    "prix unitaire .pu",           "#909090", "#ffffff", 14, False, "normal", 3.19),
    ("brut",    "mention promo .aide",         "#8c8c8c", "#f7f7f7", 13, False, "normal", 3.14),
    ("brut",    "lien continuer a.cont",       "#8d8d8d", "#ffffff", 14, False, "normal", 3.32),
    ("brut",    "lien supprimer a.x",          "#8a8a8a", "#ffffff", 13, False, "normal", 3.45),
    # panier-brut.html - les témoins sains, pour que le défaut soit isolé
    ("brut",    "corps de page body",          "#3a3a3a", "#ffffff", 15, False, "normal", 11.37),
    ("brut",    "en-tête de colonne th",       "#6f6f6f", "#ffffff", 13, True,  "normal", 5.02),
    ("brut",    "bouton div .btn-valider",     "#333333", "#eeeeee", 15, True,  "normal", 10.89),
    ("brut",    "bouton quantité .q",          "#3a3a3a", "#f0f0f0", 11, False, "normal", 9.98),
    # panier-relance.html - la régression, et ce qui a été corrigé
    ("relance", "bouton valider .btn-valider", "#ffffff", "#a8cf45", 15, True,  "normal", 1.80),
    ("relance", "étiquette promo label",       "#3a3a3a", "#ffffff", 14, False, "normal", 11.37),
    ("relance", "bouton quantité .q",          "#3a3a3a", "#f0f0f0", 16, False, "normal", 9.98),
    # les quatre contrastes non traités subsistent à l'identique
    ("relance", "prix unitaire .pu",           "#909090", "#ffffff", 14, False, "normal", 3.19),
    ("relance", "mention promo .aide",         "#8c8c8c", "#f7f7f7", 13, False, "normal", 3.14),
    ("relance", "lien continuer a.cont",       "#8d8d8d", "#ffffff", 14, False, "normal", 3.32),
    ("relance", "lien supprimer a.x",          "#8a8a8a", "#ffffff", 13, False, "normal", 3.45),
    # panier-relique.html - ce qui a été redressé
    ("relique", "bouton valider",              "#ffffff", "#1e7a3c", 15, True,  "normal", 5.38),
    ("relique", "bouton désactivé (valider)",  "#9aa39c", "#e8efe9", 15, True,  "normal", 2.22),
    ("relique", "prix unitaire .pu",           "#6b6b6b", "#ffffff", 14, False, "normal", 5.33),
    ("relique", "mention promo .aide",         "#5f5f5f", "#f2f4f2", 13, False, "normal", 5.78),
    ("relique", "lien continuer a.cont",       "#1a56b0", "#ffffff", 14, False, "normal", 7.00),
    ("relique", "lien supprimer a.x",          "#5f5f5f", "#ffffff", 14, False, "normal", 6.39),
    ("relique", "message d'erreur .err",       "#a12622", "#fdf1f0", 14, False, "normal", 6.75),
    ("relique", "message de succès .ok",       "#155f2e", "#eff7f1", 14, False, "normal", 7.11),
    ("relique", "panier vide .vide",           "#5f5f5f", "#f2f4f2", 15, False, "normal", 5.78),
    ("relique", "étiquette promo label",       "#3a3a3a", "#ffffff", 14, False, "normal", 11.37),
]

# --- Tailles de cible codées (côté CSS, en px, zoom 100 %, DPR 1) -----------
# ref = le seuil réellement visé par le constat (2.5.8 AA = 24 ; 2.5.5 AAA = 44)
Cibles = [
    ("brut",    "boutons - et + quantité .q",   18, 18, 24),
    ("brut",    "lien supprimer a.x",           14, 14, 24),
    ("brut",    "champ quantité input.qty",     40, 26, 24),
    ("brut",    "champ code promo #promo",     220, 34, 24),
    ("relance", "boutons - et + quantité .q",   44, 44, 44),
    ("relance", "lien supprimer a.x",           14, 14, 24),
    ("relance", "champ quantité input.qty",     40, 26, 24),
    ("relique", "boutons - et + quantité .q",   44, 44, 44),
    ("relique", "lien supprimer a.x",           24, 24, 44),
    ("relique", "champ quantité input.qty",     48, 44, 44),
]

# --- Le logo, encodé en data URI : aucune requête, fichier monofichier ------
LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
        '<rect width="32" height="32" rx="6" fill="#2e7d32"/>'
        '<path d="M7 12h18l-2.4 12H9.4z" fill="#fff"/>'
        '<path d="M12 12a4 4 0 0 1 8 0" fill="none" stroke="#fff" stroke-width="2"/></svg>')


def lineaire(c8):
    """Convertit un canal 8 bits en luminance linéaire (formule WCAG)."""
    c = c8 / 255.0
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def luminance(hexa):
    """Luminance relative d'une couleur #rrggbb."""
    h = hexa.lstrip("#")
    r, v, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return 0.2126 * lineaire(r) + 0.7152 * lineaire(v) + 0.0722 * lineaire(b)


def contraste(a, b):
    """Rapport de contraste entre deux couleurs, toujours >= 1."""
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def seuil_aa(categorie):
    """Seuil AA selon la catégorie de texte."""
    return 3.0 if categorie == "grand" else 4.5


# --- Panier : les deux écritures JavaScript du pack -------------------------
# Prix en centimes (entiers). None = ligne retirée de l'écran par le "x".
LIGNES = [
    ("Œufs plein air, ferme des Trois Pommiers", 340),
    ("Pain de seigle au levain, boulangerie Aïcha", 420),
    ("Miel de châtaignier, rucher du Causse", 950),
]
CODES = {"PANIER10": 10, "VERGER5": 5}    # pourcentage de remise


def jsround(x):
    """Émule Math.round() de JS : au milieu, on arrête à 0,5 au-dessus.

    Python round() arrondit au pair (banker's rounding) : round(102,5) vaut 102,
    Math.round(102,5) vaut 103. Reproduire le JS exige cette fonction.
    """
    return int(math.floor(x + 0.5))


def tofixed2(v):
    """Émule (v).toFixed(2) de JS : renvoie seule la chaine affichee."""
    return ("%.2f" % v).replace(".", ",") + " €"


def auMilieu(v):
    """Vrai si la valeur tombe à 1e-9 près pile au milieu d'un centime.

    Dans ce cas, le dernier chiffre affiché se joue à rien : une réécriture du
    calcul (flottants, centimes, arrondi différent) peut changer l'affichage.
    Ces scénarios-là sont à revérifier si le code des montants change.
    """
    return abs(v * 100.0 - math.floor(v * 100.0) - 0.5) < 1e-9


def chemin_flottant(qte, code):
    """panier-brut.html et panier-relance.html : euros flottants, puis *0,90 ou *0,95."""
    t = 0.0
    for (nom, pu), q in zip(LIGNES, qte):
        if q is None:
            continue
        t += q * (pu / 100.0)
    if code in CODES:
        t = t * (1.0 - CODES[code] / 100.0)
    return tofixed2(t)


def chemin_centimes(qte, code):
    """panier-relique.html : centimes entiers, remise en Math.round."""
    t = 0
    for (nom, pu), q in zip(LIGNES, qte):
        if q is None:
            continue
        t += q * pu
    if code in CODES:
        t -= jsround(t * CODES[code] / 100.0)
    return tofixed2(t / 100.0)


SCENARIOS = [
    ("initial (2, 1, 1), sans code",              (2, 1, 1),       ""),
    ("initial + PANIER10",                        (2, 1, 1),  "PANIER10"),
    ("initial + VERGER5",                         (2, 1, 1),   "VERGER5"),
    ("- sur ligne 1 (1, 1, 1)",                   (1, 1, 1),          ""),
    ("- sur ligne 1 + PANIER10",                  (1, 1, 1),  "PANIER10"),
    ("quantité ligne 1 portee a 3 (3, 1, 1)",     (3, 1, 1),          ""),
    ("quantite ligne 1 portee a 3 + VERGER5",     (3, 1, 1),   "VERGER5"),
    ("ligne 1 retiree (x, 1, 1)",           (None, 1, 1),          ""),
    ("ligne 1 retiree + PANIER10",           (None, 1, 1),  "PANIER10"),
    ("panier vide (x, x, x)",                (None, None, None),    ""),
]

derives = []

print("== CONTRASTES (formule WCAG recalculée, seuil AA) ==")
for fichier, endroit, fg, bg, px, gras, cat, attendu in Paires:
    r = contraste(fg, bg)
    s = seuil_aa(cat)
    etat = "OK    " if r >= s else "ÉCHEC "
    taille = "%d px%s" % (px, ", gras" if gras else "")
    print("%-8s %-28s %-15s %6.2f:1  %-6s %-11s seuil AA %.1f  registre %.2f"
          % (fichier, endroit, fg + "/" + bg, r, etat, taille, s, attendu))
    if abs(r - attendu) > 0.01:
        derives.append("%s / %s : calcule %.2f, registre %.2f" % (fichier, endroit, r, attendu))

print()
print("== TAILLES DE CIBLE codées (px CSS, zoom 100 %) ==")
for fichier, endroit, w, h, mini in Cibles:
    etat = "OK   " if (w >= mini and h >= mini) else "ÉCHEC"
    ref = "SC 2.5.8 AA (24)" if mini == 24 else "SC 2.5.5 AAA (44)"
    print("%-8s %-30s %3dx%-3d px  %s  cible de %s" % (fichier, endroit, w, h, etat, ref))

print()
print("== MONTANTS : les deux écritures JS, scénario par scénario ==")
print("   (colonne A = brut et relance, flottants ; colonne B = relique, centimes)")
for libelle, qte, code in SCENARIOS:
    a = chemin_flottant(qte, code)
    b = chemin_centimes(qte, code)
    # Contrôle indépendant : on réévalue la valeur flottante brute, sans repasser
    # par chemin_flottant, pour savoir si le dernier chiffre affiché se joue de
    # très près. Le marqueur reste hors des chaînes comparées : il ne doit pas
    # faire croire à un écart entre les deux écritures.
    brute = sum(q * (pu / 100.0) for (nom, pu), q in zip(LIGNES, qte) if q is not None)
    if code in CODES:
        brute = brute * (1.0 - CODES[code] / 100.0)
    marqueur = "   <-- dernier chiffre joue au milieu d'un centime" if auMilieu(brute) else ""
    ecart = "" if a == b else "   <<< ÉCART entre les deux écritures"
    print("  %-38s A: %-9s B: %-9s%s%s" % (libelle, a, b, ecart, marqueur))

print()
print("== SOUS-TOTAUX d'une ligne, écriture centimes (relique) ==")
for q in (0, 1, 2, 3):
    colonnes = [tofixed2(q * pu / 100.0) for _, pu in LIGNES]
    print("  quantité %d : ligne 1 %s | ligne 2 %s | ligne 3 %s"
          % (q, colonnes[0], colonnes[1], colonnes[2]))

print()
print("== ÉTATS (à reproduire à la main dans le fichier) ==")
print('  quantité non numérique "abc" : brut/relance -> parseInt = NaN -> total "NaN €" ;')
print("                                 relique -> garde-fou, la quantité repasse à 1")
print("  quantité 0 saisie            : brut/relance -> %s sous-total, aucun message ;"
      % tofixed2(0))
print("                                 relique -> corrigée à 1 avec message d'erreur")
print("  quantité 2, 0, 1 (brut)      : total %s"
      % tofixed2(2 * 3.40 + 0 * 4.20 + 1 * 9.50))
print('  code inconnu "BONJOUR"     : brut/relance -> aucun message ; relique -> "Code inconnu"')

print()
print("== DATA URI du logo (recollé dans les trois <img>) ==")
uri = "data:image/svg+xml;base64," + base64.b64encode(LOGO.encode("utf-8")).decode("ascii")
print(uri)
print("(longueur : %d caractères ; le fichier ne fait donc aucune requete)" % len(uri))

print()
if derives:
    print("DÉRIVE : %d valeur(s) ne correspondent pas au registre" % len(derives))
    for d in derives:
        print("  " + d)
    raise SystemExit(1)
print("Aucune dérive : les %d contrastes recalculés correspondent aux valeurs recopiées "
      "du registre. Les %d cotes et les montants sont imprimés sans comparaison : "
      "le script ne lit aucun fichier HTML."
      % (len(Paires), len(Cibles)))
