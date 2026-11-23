"""Repamoto : motos d'occasion, motos accidentées et pièces détachées d'occasion (fictif)."""
from composants import (GRIS, barre_tri, bouton, champ, contenu, entete, facettes, fil, grille, hero, img, marge, mobile, pagination,
                        pied, points_carrousel, puces_filtres, titre_section)
from maquette import Ecran

NOM = "Repamoto"
CHARTE = "repamoto"
ORANGE, ANTHRACITE = "#F25C05", "#1E1E1E"
T = {"nom": "REPAMOTO", "logo": ANTHRACITE, "primaire": ANTHRACITE, "accent": ORANGE, "sur_accent": "#FFFFFF", "voile": "#000000",
     "pied": ANTHRACITE, "bandeau": "Livraison des pièces en 48 h · Motos contrôlées sur 120 points · Paiement en 4 fois sans frais"}
LIENS = ["Motos d'occasion", "Motos accidentées", "Pièces détachées", "Reprise", "Atelier"]
ACTIONS = ("Compte", "Panier (3)")
PIED = [("Acheter", ["Motos d'occasion", "Motos accidentées", "Pièces détachées", "Équipement"]),
        ("Services", ["Faire reprendre ma moto", "Livraison et retours", "Garantie pièces", "Financement"]),
        ("Repamoto", ["Qui sommes-nous", "Nos dépôts", "Recrutement", "Contact"])]
MOTOS = [("Varane CR 650", "2019 · 21 400 km · 650 cm³", "5 290 €", "moto-1"),
         ("Korso Street 900", "2020 · 14 800 km · 900 cm³", "7 450 €", "moto-2"),
         ("Orbella Café 400", "2018 · 32 100 km · 400 cm³", "3 990 €", "moto-3"),
         ("Selva Classic 500", "2017 · 27 600 km · 500 cm³", "3 490 €", "moto-4"),
         ("Halden Bobber 1200", "2021 · 9 300 km · 1 200 cm³", "9 890 €", "moto-5"),
         ("Strato Scrambler 800", "2019 · 18 700 km · 800 cm³", "6 690 €", "moto-6")]
ACCIDENTEES = [("Selva Classic 500", "Choc avant · fourche à remplacer", "1 450 €", "accidentee-1"),
               ("Varane CR 650", "Dégâts moteur · non roulante", "990 €", "accidentee-2"),
               ("Strato RS 750", "Carénage et réservoir abîmés", "2 190 €", "accidentee-3"),
               ("Orbella Café 400", "Chute latérale · roulante", "1 780 €", "accidentee-4")]


def carte(e, x, y, l, donnees, badge, ton):
    nom, meta, prix, image = donnees
    e.rect(f"Carte {nom}", x, y, l, 360, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
    e.image(f"Photo {nom}", x, y, l, 200, img("repamoto", image), rayon=8)
    e.instance(f"Badge/{ton}", x + 12, y + 12, nom=f"Badge {badge}", libelle=badge)
    h = e.texte(nom, x + 16, y + 216, l - 32, 19, 700, GRIS["texte"])
    e.texte(meta, x + 16, y + 224 + h, l - 32, 14, 400, GRIS["doux"])
    e.texte(prix, x + 16, y + 300, l - 32, 26, 800, ORANGE)


def carte_moto(e, x, y, l, i):
    carte(e, x, y, l, MOTOS[i % len(MOTOS)], "Occasion garantie", "Succès")


def carte_accidentee(e, x, y, l, i):
    carte(e, x, y, l, ACCIDENTEES[i % len(ACCIDENTEES)], "Accidentée", "Avertissement")


def section_carrousel(e, titre, lien):
    titre_section(e, titre)
    if not mobile(e):
        x = e.largeur - marge(e) - 104
        e.texte(lien + "  →", x - 276, e.y - 51, 260, 16, 700, GRIS["texte"], "right")
        for k, (sens, icone) in enumerate((("précédent", "chevron-left"), ("suivant", "chevron-right"))):
            e.instance("Bouton icône/Contour", x + k * 56, e.y - 60, nom=f"Flèche {sens}", nom_icone=icone)


def accueil(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    hero(e, T, img("repamoto", "hero-foret"), "Des motos d'occasion qui ont encore de la route",
         "Plus de 800 motos contrôlées et 40 000 pièces d'occasion testées, expédiées partout en France.", "Voir les motos",
         "Trouver une pièce", reserve=0 if mobile(e) else 70)
    for k in range(3):
        e.rect(f"Slide {k + 1}", e.largeur // 2 - 36 + k * 28, e.y - (14 if mobile(e) else 94), 20 if k == 0 else 12, 6, ORANGE if k == 0 else "#FFFFFF",
               rayon=3, opacite=1 if k == 0 else 0.7)
    if not mobile(e):
        for k, (sens, icone) in enumerate((("précédent", "chevron-left"), ("suivant", "chevron-right"))):
            e.instance("Bouton icône/Contour", 24 if k == 0 else e.largeur - 68, e.y - 308, nom=f"Slider {sens}", nom_icone=icone)
    # Recherche pièce par modèle
    if mobile(e):
        e.y += 32
        e.texte("Trouver une pièce pour ma moto", m, e.y, contenu(e), 22, 800, GRIS["texte"])
        e.y += 44
        for lib, val in (("Marque", "Varane"), ("Modèle", "CR 650"), ("Année", "2019")):
            e.y += champ(e, lib, m, e.y, contenu(e), val) + 12
        bouton(e, "Voir les 312 pièces compatibles", m, e.y, ORANGE, l=contenu(e))
        e.y += 48
    else:
        y = e.y - 70
        e.rect("Recherche pièce", m, y, contenu(e), 170, "#FFFFFF", rayon=10, bordure=GRIS["trait"])
        e.texte("Trouver une pièce pour ma moto", m + 24, y + 22, 600, 20, 800, GRIS["texte"])
        l = (contenu(e) - 48 - 3 * 16 - 300) // 3
        for k, (lib, val) in enumerate((("Marque", "Varane"), ("Modèle", "CR 650"), ("Année", "2019"))):
            champ(e, lib, m + 24 + k * (l + 16), y + 66, l, val)
        bouton(e, "Voir les 312 pièces compatibles", m + contenu(e) - 324, y + 90, ORANGE, l=300)
        e.y += 100
    section_carrousel(e, "Motos d'occasion", "Toutes les motos")
    grille(e, 4, 4, carte_moto, 360, defilement=True)
    points_carrousel(e, 4, ORANGE)
    section_carrousel(e, "Motos accidentées", "Toutes les accidentées")
    grille(e, 4, 4, carte_accidentee, 360, defilement=True)
    points_carrousel(e, 4, ORANGE)
    # Bannière promo pièces
    e.y += 72
    if mobile(e):
        h = 500
        e.rect("Bannière pièces", 0, e.y, e.largeur, h, ANTHRACITE)
        e.image("Visuel pièces", 0, e.y, e.largeur, 200, img("repamoto", "promo-outils"))
        y = e.y + 228
        l = contenu(e)
    else:
        h = 360
        e.rect("Bannière pièces", 0, e.y, e.largeur, h, ANTHRACITE)
        e.image("Visuel pièces", e.largeur // 2, e.y, e.largeur // 2, h, img("repamoto", "promo-outils"))
        y = e.y + 64
        l = 560
    e.instance("Badge/Avertissement", m, y, nom="Étiquette promo", libelle="Jusqu'au 31 octobre")
    y += 48
    y += e.texte("-20 % sur les pièces moteur", m, y, l if mobile(e) else 640, 30 if mobile(e) else 44, 800, "#FFFFFF", interligne=1.1) + 12
    y += e.texte("Carburateurs, embrayages, culasses : démontées sur nos motos, testées au banc et garanties 6 mois.", m, y, l,
                 16 if mobile(e) else 18, 400, "#D5D7DB") + 24
    bouton(e, "J'en profite", m, y, ORANGE)
    e.y += h
    # Marques
    titre_section(e, "Nos marques démontées")
    marques = ["VARANE", "KORSO", "ORBELLA", "SELVA", "HALDEN", "STRATO"]

    def marque(e, x, y, l, i):
        e.rect(f"Logo {marques[i]}", x, y, l, 88, GRIS["fond"], rayon=8)
        e.texte(marques[i], x, y + 30, l, 20, 800, ANTHRACITE, "center")
    grille(e, 6, 6, marque, 88, colonnes_mobile=3, ecart=16)
    # Réassurance
    titre_section(e, "Pourquoi Repamoto ?")
    arguments = [("Motos contrôlées", "120 points vérifiés et historique d'entretien fourni.", "shield-check"),
                 ("Pièces garanties 6 mois", "Chaque pièce est testée avant d'être mise en vente.", "award"),
                 ("Expédition en 48 h", "Colis suivi, retour gratuit sous 30 jours.", "truck"),
                 ("Reprise de votre moto", "Estimation en ligne, même accidentée ou non roulante.", "repeat")]

    def argument(e, x, y, l, i):
        e.rect(f"Argument {arguments[i][0]}", x, y, l, 150, "#FFFFFF", rayon=8, bordure=GRIS["trait"])
        e.rect("Pastille pictogramme", x + 20, y + 20, 40, 40, ORANGE, rayon=20)
        e.icone(arguments[i][2], x + 30, y + 30, 20, "#FFFFFF")
        h = e.texte(arguments[i][0], x + 20, y + 74, l - 40, 17, 700, GRIS["texte"])
        e.texte(arguments[i][1], x + 20, y + 80 + h, l - 40, 14, 400, GRIS["doux"])
    grille(e, 4, 4, argument, 150, colonnes_mobile=1, ecart=16)
    pied(e, T, PIED)


def listing(e):
    m = marge(e)
    entete(e, T, LIENS, ACTIONS)
    fil(e, "Accueil", "Motos d'occasion")
    e.texte("Motos d'occasion", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 64
    groupes = [("Marque", ["Toutes (245)", "Varane (78)", "Korso (61)", "Orbella (49)", "Selva (32)"]),
               ("Cylindrée", ["Toutes", "Moins de 500 cm³", "500 à 800 cm³", "Plus de 800 cm³"]),
               ("Année", ["Toutes", "2022 et plus", "2018 à 2021", "Avant 2018"]),
               ("État", ["Occasion garantie", "Accidentée roulante", "Accidentée non roulante"]),
               ("Prix", ["Tous les prix", "Moins de 3 000 €", "3 000 à 6 000 €", "Plus de 6 000 €"])]
    if mobile(e):
        demi = (contenu(e) - 12) // 2
        bouton(e, "Filtrer (1)", m, e.y, ANTHRACITE, l=demi)
        bouton(e, "Trier", m + demi + 12, e.y, ANTHRACITE, l=demi, contour=True)
        e.y += 64
        e.texte("245 motos", m, e.y, contenu(e), 16, 600, GRIS["texte"])
        e.y += 36
        grille(e, 4, 1, carte_moto, 360, ecart=16, colonnes_tablette=2)
    else:
        lf = 280
        hf = facettes(e, m, e.y, lf, groupes, ORANGE, {"Toutes (245)", "Toutes", "Occasion garantie", "Tous les prix"})
        x, l, y = m + lf + 40, contenu(e) - lf - 40, e.y
        y += barre_tri(e, x, y, l, "245 motos", ORANGE)
        y += puces_filtres(e, x, y, ["Occasion garantie"], ANTHRACITE)
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(9):
            carte_moto(e, x + (i % cols) * (lc + ecart), y + (i // cols) * (360 + ecart), lc, i)
        e.y = max(y + 3 * 384, e.y + hf)
    pagination(e, ORANGE)
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Listing motos", ecrans(listing))]
