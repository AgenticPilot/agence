"""Wering Foundation : fondation d'entreprise engagée contre les violences faites aux femmes (fictif)."""
from composants import (GRIS, bouton, colonnes, contenu, fil, grille, img, largeurs_une, marge, mobile, pagination, pied, points_carrousel,
                        tablette, titre_section)
from maquette import Ecran

NOM = "Wering"
CHARTE = "wering"
BAIE, ROSE, NUIT = "#A23B72", "#FBEFF3", "#2A1F2D"
T = {"nom": "WERING FOUNDATION", "logo": NUIT, "primaire": BAIE, "accent": BAIE, "sur_accent": "#FFFFFF", "pied": NUIT}
LIENS = ["Programmes", "Gouvernance", "Newsroom"]
PIED = [("La fondation", ["Programmes", "Gouvernance", "Newsroom"]),
        ("Contact", ["contact@wering-foundation.invalid", "Nous suivre"]),
        ("Informations", ["Conditions d'utilisation", "Cookies", "Confidentialité", "Site du groupe Wering"])]
MISSIONS = [("Soutenir les survivantes", "Des services centrés sur les victimes : refuges, écoute, accompagnement juridique.", "mission-soutenir"),
            ("Prévenir avec les jeunes générations", "Des programmes d'éducation à l'égalité dès l'école primaire.", "mission-prevenir"),
            ("Mobiliser nos réseaux", "Former nos équipes et entraîner d'autres entreprises dans ce combat.", "mission-mobiliser")]
ACTUS = [("Programmes", "Deux parents sur trois disent que leurs fils n'osent pas parler de leurs peurs", "8 octobre 2026", "actu-1"),
         ("Recherche", "Protéger les plus jeunes des relations abusives : notre nouvelle étude", "24 septembre 2026", "actu-2"),
         ("Événements", "Rencontre annuelle des partenaires : six pays autour de la table", "12 septembre 2026", "actu-3"),
         ("Programmes", "Une masculinité bienveillante s'apprend dès l'enfance", "2 septembre 2026", "actu-4")]
PAYS = [("France", "Maison des Tilleuls", "Accueil de jour et hébergement d'urgence, 1 200 femmes accompagnées par an."),
        ("Italie", "Rete Donne Libere", "Réseau de 40 centres d'écoute dans le nord du pays."),
        ("Royaume-Uni", "Haven Women's Aid", "Refuges et soutien juridique pour les femmes et leurs enfants."),
        ("États-Unis", "Brave Boys Project", "Programme scolaire sur l'égalité et la masculinité bienveillante."),
        ("Mexique", "Casa Alba", "Accompagnement des survivantes vers l'emploi."),
        ("Corée du Sud", "Haneul Center", "Ligne d'écoute et sensibilisation des entreprises.")]


def entete_wering(e):
    m = marge(e)
    h = 64 if mobile(e) else 88
    e.rect("En-tête", 0, e.y, e.largeur, h, "#FFFFFF", bordure=GRIS["trait"])
    e.texte("WERING", m, e.y + (12 if mobile(e) else 18), 200, 20 if mobile(e) else 24, 800, NUIT)
    e.texte("FOUNDATION", m, e.y + (36 if mobile(e) else 48), 200, 11 if mobile(e) else 12, 600, BAIE)
    if mobile(e):
        e.instance("Bouton icône/Fantôme", e.largeur - m - 44, e.y + 10, nom="Bouton Menu", nom_icone="menu")
    else:
        x = e.largeur - m - 140 - 3 * 150
        for lien in LIENS:
            e.texte(lien.upper(), x, e.y + 34, 140, 14, 700, NUIT)
            x += 150
        bouton(e, "Nous soutenir", e.largeur - m - 140, e.y + 22, BAIE, l=140)
    e.y += h


def carte_actu(e, x, y, l, art, h_img=220):
    """Image, catégorie, titre et lien de lecture. Renvoie la hauteur."""
    cat, titre, date, image = art
    e.image(f"Visuel {titre[:30]}", x, y, l, h_img, img("wering", image), rayon=4)
    yy = y + h_img + 16
    yy += e.texte(f"{cat.upper()} · {date}", x, yy, l, 12, 700, BAIE) + 8
    yy += e.texte(titre, x, yy, l, 18, 700, NUIT, interligne=1.25) + 12
    e.texte("Lire la suite  →", x, yy, l, 14, 700, NUIT)
    return yy + 20 - y


def accueil(e):
    m = marge(e)
    entete_wering(e)
    # Carrousel d'en-tête : texte centré sur la photo
    h = 520 if mobile(e) else 640
    e.image("Visuel en-tête", 0, e.y, e.largeur, h, img("wering", "hero"))
    e.rect("Voile en-tête", 0, e.y, e.largeur, h, NUIT, opacite=0.55)
    l = contenu(e) if mobile(e) else 820
    x = (e.largeur - l) // 2
    y = e.y + (h - (260 if mobile(e) else 300)) // 2
    y += e.texte("Stop aux violences. Améliorer la vie des femmes.", x, y, l, 34 if mobile(e) else 56, 800, "#FFFFFF", "center", interligne=1.1) + 20
    y += e.texte("Contre les violences faites aux femmes depuis 2008.", x, y, l, 18 if mobile(e) else 22, 400, "#FFFFFF", "center") + 32
    bouton(e, "Notre histoire  →", e.largeur // 2 - 100, y, BAIE, l=200)
    if not mobile(e):
        for k, (sens, icone) in enumerate((("précédent", "chevron-left"), ("suivant", "chevron-right"))):
            e.instance("Bouton icône/Contour", 32 if k == 0 else e.largeur - 76, e.y + h // 2 - 22, nom=f"Diapositive {sens}", nom_icone=icone)
    for k in range(3):
        e.rect(f"Diapositive {k + 1}", e.largeur // 2 - 30 + k * 24, e.y + h - 32, 16, 4, "#FFFFFF", opacite=1 if k == 0 else 0.5)
    e.y += h
    # Missions
    e.y += 72
    l = contenu(e) if mobile(e) else 860
    x = (e.largeur - l) // 2
    e.y += e.texte("ÉRADIQUER LES VIOLENCES QUI TOUCHENT UNE FEMME SUR TROIS DANS LE MONDE", x, e.y, l, 24 if mobile(e) else 32, 800, NUIT, "center",
                   interligne=1.2) + 20
    e.y += e.texte("Forte de quinze ans d'engagement, la fondation agit avec des partenaires féministes à trois niveaux pour un changement réel "
                   "et durable, dans les six pays où le groupe Wering est présent.", x, e.y, l, 17, 400, GRIS["doux"], "center") + 48

    def mission(e, x, y, l, i):
        titre, texte, image = MISSIONS[i]
        e.image(f"Mission {titre}", x, y, l, 240, img("wering", image), rayon=4)
        hh = e.texte(titre.upper(), x, y + 264, l, 17, 800, NUIT)
        e.texte(texte, x, y + 272 + hh, l, 15, 400, GRIS["doux"])
    grille(e, 3, 3, mission, 380, colonnes_mobile=1, ecart=32)
    # Programmes : témoignage d'une partenaire sur fond rose
    e.y += 80
    debut = len(e.elements)
    y0 = e.y
    e.y += 64
    if mobile(e):
        e.texte("NOS PROGRAMMES POUR UN CHANGEMENT DURABLE", m, e.y, contenu(e), 22, 800, NUIT)
        e.y += 72
    else:
        e.texte("NOS PROGRAMMES POUR UN CHANGEMENT DURABLE", m, e.y, 760, 30, 800, NUIT)
        bouton(e, "Découvrir nos programmes  →", e.largeur - m - 280, e.y, BAIE, l=280)
        e.y += 80
    if mobile(e):
        e.image("Visuel programmes", m, e.y, contenu(e), 220, img("wering", "programmes"), rayon=4)
        e.y += 244
        x, l = m, contenu(e)
    else:
        e.image("Visuel programmes", m, e.y, contenu(e) // 2 - 24, 420, img("wering", "programmes"), rayon=4)
        x, l = m + contenu(e) // 2 + 24, contenu(e) // 2 - 24
    y = e.y + (0 if mobile(e) else 40)
    y += e.texte("HAVEN WOMEN'S AID · ROYAUME-UNI", x, y, l, 13, 800, BAIE) + 16
    y += e.texte("« Le temps passé au refuge a changé nos vies. J'y ai rencontré les femmes les plus fortes que je connaisse, "
                 "capables de se relever après avoir tout perdu. »", x, y, l, 20 if mobile(e) else 24, 400, NUIT, interligne=1.35) + 16
    y += e.texte("Une survivante accompagnée par notre partenaire", x, y, l, 14, 600, GRIS["doux"])
    e.y = max(y, e.y + (0 if mobile(e) else 420)) + 48
    if mobile(e):
        bouton(e, "Découvrir nos programmes", m, e.y, BAIE, l=contenu(e))
        e.y += 68
    points_carrousel(e, 3, BAIE)
    e.y += 56
    e.elements.insert(debut, {"t": "rect", "nom": "Fond programmes", "x": 0, "y": y0, "l": e.largeur, "h": e.y - y0, "c": ROSE, "r": 0, "b": None, "o": 1})
    # Actualités
    titre_section(e, "LES DERNIÈRES ACTUALITÉS", "Toutes les actualités", y_marge=72)
    if not mobile(e) or tablette(e):
        hc = max(carte_actu(Ecran("Mesure", 0), 0, 0, largeurs_une(e, 32)[1], art) for art in ACTUS[1:3])
        grille(e, 3, 3, lambda e, x, y, l, i, h_img=220: carte_actu(e, x, y, l, ACTUS[i], h_img), hc, ecart=32, une=220)
    else:
        hmax = 0
        for i, art in enumerate(ACTUS[:3]):
            y = e.y + i * (hmax + 32)
            hmax = max(hmax, carte_actu(e, m, y, contenu(e), art))
        e.y += 3 * (hmax + 32) - 32
    # Histoires et témoignages : mosaïque façon réseau social
    e.y += 80
    e.y += e.texte("Histoires, témoignages et plus encore.", m, e.y, contenu(e), 22 if mobile(e) else 28, 700, NUIT, "center") + 12
    e.texte("@weringfoundation", m, e.y, contenu(e), 15, 700, BAIE, "center")
    e.y += 40

    def histoire(e, x, y, l, i):
        e.image(f"Histoire {i + 1}", x, y, l, l, img("wering", f"histoire-{i + 1}"), rayon=4)
    cols = colonnes(e, 4, 2, 4)
    lc = (contenu(e) - (cols - 1) * 16) // cols
    grille(e, 4, 4, histoire, lc, colonnes_mobile=2, ecart=16, colonnes_tablette=4)
    # Bandeau d'impact
    e.y += 80
    h = 520 if mobile(e) else 420
    e.rect("Bandeau impact", 0, e.y, e.largeur, h, NUIT)
    if mobile(e):
        e.image("Visuel impact", 0, e.y, e.largeur, 240, img("wering", "impact"))
        y, x, l = e.y + 272, m, contenu(e)
    else:
        e.image("Visuel impact", e.largeur // 2, e.y, e.largeur // 2, h, img("wering", "impact"))
        y, x, l = e.y + 130, m, e.largeur // 2 - 2 * m
    y += e.texte("CONTRIBUER À UN CHANGEMENT DURABLE", x, y, l, 24 if mobile(e) else 34, 800, "#FFFFFF", interligne=1.15) + 28
    bouton(e, "Notre rapport d'impact (PDF)", x, y, BAIE, icone="download", l=300)
    e.y += h
    pied(e, T, PIED)


def newsroom(e):
    m = marge(e)
    entete_wering(e)
    h = 220 if mobile(e) else 280
    e.rect("Bandeau newsroom", 0, e.y, e.largeur, h, ROSE)
    e.texte("NEWSROOM", m, e.y + h // 2 - (40 if mobile(e) else 52), contenu(e), 34 if mobile(e) else 52, 800, NUIT, "center")
    e.texte("Toute l'actualité de la fondation", m, e.y + h // 2 + (12 if mobile(e) else 20), contenu(e), 17, 400, GRIS["doux"], "center")
    e.y += h + 40
    x = m
    for k, cat in enumerate(("Toutes", "Programmes", "Recherche", "Événements", "Rapports")):
        lo, _ = e.instance("Onglet/Actif" if k == 0 else "Onglet/Inactif", x, e.y, nom=f"Onglet {cat}", libelle=cat)
        x += lo + 8
    e.y += 44
    e.rect("Trait onglets", m, e.y, contenu(e), 1, GRIS["trait"])
    e.y += 40
    articles = ACTUS + ACTUS[:2]
    cols = colonnes(e, 3)
    lc = (contenu(e) - (cols - 1) * 32) // cols
    y, h_rangee = e.y, 0
    for i, art in enumerate(articles):
        if i and i % cols == 0:
            y += h_rangee + 40
            h_rangee = 0
        h_rangee = max(h_rangee, carte_actu(e, m + (i % cols) * (lc + 32), y, lc, art))
    e.y = y + h_rangee
    pagination(e, BAIE, pages=3)
    pied(e, T, PIED)


def programmes(e):
    m = marge(e)
    entete_wering(e)
    fil(e, "Accueil", "Programmes")
    # Introduction
    if mobile(e):
        e.image("Illustration programmes", m, e.y, contenu(e), 220, img("wering", "programmes-intro"), rayon=4)
        e.y += 244
        x, l = m, contenu(e)
    else:
        e.image("Illustration programmes", m + contenu(e) // 2 + 24, e.y, contenu(e) // 2 - 24, 420, img("wering", "programmes-intro"), rayon=4)
        x, l = m, contenu(e) // 2 - 48
    y = e.y + (0 if mobile(e) else 48)
    y += e.texte("NOS PROGRAMMES POUR UN CHANGEMENT DURABLE", x, y, l, 28 if mobile(e) else 40, 800, NUIT, interligne=1.15) + 20
    y += e.texte("Pour soutenir des initiatives locales à fort impact, nous entretenons un dialogue étroit avec un nombre choisi de partenaires, "
                 "des réseaux de terrain aux organisations spécialisées, dans six pays.", x, y, l, 17, 400, GRIS["doux"], interligne=1.5)
    e.y = max(y, e.y + (0 if mobile(e) else 420))
    # Chiffres clés
    e.y += 64
    chiffres = [("15 ans", "d'engagement"), ("6 pays", "d'intervention"), ("24", "partenaires"), ("38 000", "femmes accompagnées en 2025")]

    def chiffre(e, x, y, l, i):
        val, lib = chiffres[i]
        e.rect(f"Chiffre {lib}", x, y, l, 140, ROSE, rayon=4)
        e.texte(val, x + 24, y + 28, l - 48, 34, 800, BAIE)
        e.texte(lib, x + 24, y + 82, l - 48, 15, 600, NUIT)
    grille(e, 4, 4, chiffre, 140, colonnes_mobile=2, ecart=16, colonnes_tablette=4)
    # Partenaires par pays
    titre_section(e, "SOUTENIR LES SURVIVANTES, PAYS PAR PAYS", y_marge=72)

    def partenaire(e, x, y, l, i):
        pays, nom, texte = PAYS[i]
        e.rect(f"Partenaire {nom}", x, y, l, 180, "#FFFFFF", rayon=4, bordure=GRIS["trait"])
        e.icone("map-pin", x + 24, y + 24, 18, BAIE)
        e.texte(pays.upper(), x + 50, y + 24, l - 74, 13, 800, BAIE)
        hh = e.texte(nom, x + 24, y + 60, l - 48, 19, 700, NUIT)
        e.texte(texte, x + 24, y + 68 + hh, l - 48, 15, 400, GRIS["doux"])
    grille(e, 6, 3, partenaire, 180, colonnes_mobile=1, ecart=24)
    # Besoin d'aide
    e.y += 72
    h = 300 if mobile(e) else 200
    e.rect("Besoin d'aide", m, e.y, contenu(e), h, NUIT, rayon=4)
    e.icone("phone", m + 32, e.y + 36, 28, "#FFFFFF")
    lt = contenu(e) - 64 if mobile(e) else 720
    yy = e.y + 80
    yy += e.texte("Besoin d'aide ? Vous n'êtes pas seule.", m + 32, yy, lt, 24, 800, "#FFFFFF") + 10
    e.texte("Les lignes d'écoute de nos partenaires sont gratuites, anonymes et ouvertes jour et nuit.", m + 32, yy, lt, 16, 400, "#E9DDE6")
    if mobile(e):
        bouton(e, "Trouver une aide près de chez moi", m + 32, e.y + h - 76, BAIE, l=contenu(e) - 64)
    else:
        bouton(e, "Trouver une aide près de chez moi", m + contenu(e) - 352, e.y + 78, BAIE, l=320)
    e.y += h
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Newsroom", ecrans(newsroom)), ("Programmes", ecrans(programmes))]
