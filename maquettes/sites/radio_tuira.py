"""Radio Tuira : radio d'information et de dialogue, en français et en langue locale (fictif)."""
from composants import GRIS, bouton, colonnes, contenu, fil, img, marge, mobile, pagination, pied, tablette, titre_section
from maquette import Ecran

NOM = "Radio Tuira"
CHARTE = "radio-tuira"
TERRE, NUIT, OCRE = "#B8461B", "#1C1917", "#F2A541"
T = {"nom": "RADIO TUIRA", "logo": "#FFFFFF", "primaire": TERRE, "accent": OCRE, "sur_accent": "#1C1917", "pied": NUIT}
LIENS = ["Accueil", "Actualités", "Émissions", "Magazines"]
PIED = [("La radio", ["À propos", "Nos fréquences", "Grille des programmes"]),
        ("Rubriques", ["Actualités", "Magazines", "Mini-magazines", "Vidéos"]),
        ("Contact", ["Écrire à la rédaction", "Proposer un sujet", "Presse"])]
UNE = ("Justice", "Le ministère adopte sa stratégie nationale de réinsertion des personnes détenues", "16 octobre 2026", "une-marche")
BREVES = [("Société", "Lampadaires solaires : les habitants de Kéla demandent plus de vigilance", "16 octobre 2026", "solaire"),
          ("Économie", "Saison des récoltes : les coopératives s'organisent pour le transport", "16 octobre 2026", "champs"),
          ("Politique", "Les élus locaux formés à la gestion communale", "15 octobre 2026", "conference")]
DEBAT = [("L'invité du jour", "Octobre rose : une mutuelle s'engage contre le cancer du sein", "16 octobre 2026", "invite", "#C2410C"),
         ("Le débat", "Le rôle des femmes dans la consolidation de la paix", "29 septembre 2026", "debat", "#9D174D"),
         ("L'invité de la semaine", "Abel Ngoma, maire de Sorako, répond aux auditeurs", "5 septembre 2026", "invite-semaine", "#15803D")]
MAGAZINES = [("Santé pour tous", "Santé mentale au travail : enjeux et leviers de bien-être", "14 octobre 2026", "mag-marche-nuit"),
             ("Jeunesse", "La rentrée des classes vue par les élèves de Bomi", "13 octobre 2026", "mag-ecole"),
             ("Culturama", "Rencontre avec un percussionniste qui fait danser la capitale", "13 octobre 2026", "mag-musique"),
             ("La terre et nous", "Récoltes : ce que change l'arrivée des pluies tardives", "3 octobre 2026", "mag-recolte"),
             ("Énergies", "Les panneaux solaires gagnent les centres de santé ruraux", "1er octobre 2026", "mag-energie")]
MINIS = [("Environnement", "Habiter au bord du fleuve : les maisons sur pilotis", "17 septembre 2026", "mini-pilotis"),
         ("Économie", "Au marché de nuit, les commerçantes s'éclairent au solaire", "31 août 2026", "mini-marche"),
         ("Éducation", "Un cahier pour chaque élève : bilan de la campagne", "24 août 2026", "mini-cahier"),
         ("Société", "Les veillées de quartier reviennent", "19 août 2026", "mini-lanterne"),
         ("Que dit la loi ?", "La diffamation expliquée en cinq minutes", "12 août 2026", "studio"),
         ("Santé", "Fruits de saison : ce qu'il faut savoir", "5 août 2026", "mini-fruits")]


def entete_radio(e):
    m = marge(e)
    h = 64 if mobile(e) else 80
    e.rect("En-tête", 0, e.y, e.largeur, h, TERRE)
    e.texte("RADIO TUIRA", m, e.y + (18 if mobile(e) else 24), 220, 22 if mobile(e) else 26, 800, "#FFFFFF")
    e.texte("93.7 FM", m + (150 if mobile(e) else 176), e.y + (22 if mobile(e) else 30), 80, 13, 700, OCRE)
    if mobile(e):
        bouton(e, "Direct", e.largeur - m - 152, e.y + 10, "#FFFFFF", NUIT, icone="play", petit=False, l=96)
        e.instance("Bouton icône/Fantôme", e.largeur - m - 44, e.y + 10, nom="Bouton Menu", nom_icone="menu")
    else:
        x = m + 280
        for lien in LIENS:
            e.texte(lien, x, e.y + 29, 140, 16, 700, "#FFFFFF")
            x += 112
        e.instance("Champ/Texte sans libellé", e.largeur - m - 436, e.y + 18, nom="Recherche", libelle="Rechercher", l=220)
        bouton(e, "Écouter le direct", e.largeur - m - 200, e.y + 18, "#FFFFFF", NUIT, icone="play", l=200)
    e.y += h


def bouton_lecture(e, x, y, taille=40, fond="#FFFFFF", couleur=NUIT):
    e.rect("Bouton lecture", x, y, taille, taille, fond, rayon=taille // 2)
    e.icone("play", x + taille // 2 - taille // 4 + 2, y + taille // 4, taille // 2, couleur)


def carte_article(e, x, y, l, art, h_img, sombre=False):
    """Image avec bouton de lecture, rubrique, titre et date. Renvoie la hauteur."""
    rubrique, titre, date, image = art
    e.image(f"Visuel {titre[:30]}", x, y, l, h_img, img("radio-tuira", image), rayon=6)
    bouton_lecture(e, x + l - 52, y + h_img - 52)
    yy = y + h_img + 14
    yy += e.texte(rubrique, x, yy, l, 14, 700, OCRE if sombre else TERRE) + 4
    yy += e.texte(titre, x, yy, l, 16, 700, "#FFFFFF" if sombre else GRIS["texte"]) + 6
    yy += e.texte(date, x, yy, l, 13, 400, "#A8A29E" if sombre else GRIS["doux"])
    return yy - y


def en_tete_section(e, titre, lien, couleur=None, contour="#1C1917"):
    m = marge(e)
    e.texte(titre.upper(), m, e.y, contenu(e) - (0 if mobile(e) else 260), 22 if mobile(e) else 28, 800, couleur or GRIS["texte"])
    if not mobile(e):
        bouton(e, lien, e.largeur - m - 240, e.y - 6, contour, contour=True, l=240)
    e.y += 56 if mobile(e) else 68


def rangee(e, articles, l_carte, h_img, sombre=False):
    """Carrousel : cartes posées en ligne, la dernière déborde du cadre."""
    m = marge(e)
    h = 0
    for i, art in enumerate(articles):
        h = max(h, carte_article(e, m + i * (l_carte + 20), e.y, l_carte, art, h_img, sombre))
    if not mobile(e):
        e.instance("Bouton icône/Contour", e.largeur - m - 22, e.y + h_img // 2 - 22, nom="Suivant", nom_icone="chevron-right")
    e.y += h


def accueil(e):
    m = marge(e)
    entete_radio(e)
    e.y += 48
    en_tete_section(e, "Actualités", "Toutes les actualités")
    # À la une et colonne de droite
    if mobile(e):
        e.y += carte_article(e, m, e.y, contenu(e), UNE, 220) + 24
        lj = contenu(e)
        xj = m
    else:
        lu = contenu(e) - 440
        h_une = carte_article(e, m, e.y, lu, UNE, 400)
        xj, lj = m + lu + 40, 400
    yj = e.y
    e.rect("Journal du jour", xj, yj, lj, 104, NUIT, rayon=6)
    e.texte("Le journal du jour", xj + 20, yj + 20, lj - 40, 18, 700, "#FFFFFF")
    e.texte("16 octobre 2026", xj + 20, yj + 50, 200, 13, 400, "#A8A29E")
    for k, langue in enumerate(("FR", "TU")):
        xb = xj + lj - 196 + k * 96
        e.rect(f"Édition {langue}", xb, yj + 32, 84, 40, TERRE if k == 0 else "#15803D", rayon=20)
        e.texte(langue, xb + 14, yj + 42, 30, 15, 800, "#FFFFFF")
        bouton_lecture(e, xb + 48, yj + 36, 32)
    yb = yj + 128
    for rubrique, titre, date, image in BREVES:
        e.image(f"Vignette {titre[:30]}", xj, yb, 136, 88, img("radio-tuira", image), rayon=6)
        yy = yb
        yy += e.texte(rubrique, xj + 152, yy, lj - 152, 13, 700, TERRE) + 2
        yy += e.texte(titre, xj + 152, yy, lj - 152, 15, 700, GRIS["texte"]) + 4
        e.texte(date, xj + 152, yy, lj - 152, 12, 400, GRIS["doux"])
        yb += 112
    e.y = max(e.y + (0 if mobile(e) else h_une), yb)
    # On en parle
    e.y += 64
    en_tete_section(e, "On en parle", "Toutes les émissions")
    cols = colonnes(e, 3, tablette_=3)
    lc = (contenu(e) - (cols - 1) * 24) // cols
    hmax = 0
    for i, (etiquette, titre, date, image, couleur) in enumerate(DEBAT):
        x = m + (i % cols) * (lc + 24)
        y = e.y + (i // cols) * (hmax + 24 if mobile(e) else 0)
        e.image(f"Visuel {etiquette}", x, y, lc, 220, img("radio-tuira", image), rayon=6)
        e.rect(f"Bandeau {etiquette}", x, y + 150, lc, 70, couleur, rayon=6, opacite=0.85)
        he = e.texte(etiquette, x + 20, y + 174, lc - 90, 18, 700, "#FFFFFF")
        e.elements[-1]["y"] = y + 150 + (70 - he) // 2
        bouton_lecture(e, x + lc - 56, y + 165)
        yy = y + 236
        yy += e.texte(titre, x, yy, lc, 17, 700, GRIS["texte"]) + 6
        yy += e.texte(date, x, yy, lc, 13, 400, GRIS["doux"])
        hmax = max(hmax, yy - y)
    e.y += hmax if cols == 3 else 3 * (hmax + 24) - 24
    # Vidéo
    e.y += 72
    if mobile(e):
        e.image("Vidéo", m, e.y, contenu(e), 210, img("radio-tuira", "video"), rayon=6)
        bouton_lecture(e, m + contenu(e) // 2 - 32, e.y + 73, 64)
        e.y += 230
        x, l = m, contenu(e)
    else:
        e.image("Vidéo", m, e.y, 640, 360, img("radio-tuira", "video"), rayon=6)
        bouton_lecture(e, m + 288, e.y + 148, 64)
        x, l = m + 688, contenu(e) - 688
        e.y += 80
    y = e.y
    y += e.texte("Vidéo", x, y, l, 16, 700, TERRE) + 8
    y += e.texte("Destruction des munitions obsolètes : un exemple concret de coopération", x, y, l, 22 if mobile(e) else 30, 800,
                 GRIS["texte"], interligne=1.2) + 24
    bouton(e, "Toutes nos vidéos", x, y, TERRE, l=220)
    e.y = y + 44 + (0 if mobile(e) else 136)
    # Magazines sur fond sombre
    e.y += 72
    debut = len(e.elements)
    y0 = e.y
    e.y += 56
    en_tete_section(e, "Magazines", "Tous les magazines", "#FFFFFF", "#FFFFFF")
    l_carte = (contenu(e) - 20) // 2 if tablette(e) else round(contenu(e) * 0.8) if mobile(e) else (contenu(e) - 4 * 20) // 4
    rangee(e, MAGAZINES, l_carte, 180 if mobile(e) else 170, sombre=True)
    e.y += 56
    e.elements.insert(debut, {"t": "rect", "nom": "Fond magazines", "x": 0, "y": y0, "l": e.largeur, "h": e.y - y0, "c": NUIT, "r": 0,
                              "b": None, "o": 1})
    # Mini-magazines
    e.y += 56
    en_tete_section(e, "Mini-magazines", "Tous les mini-magazines")
    l_carte = (contenu(e) - 2 * 20) // 3 if tablette(e) else round(contenu(e) * 0.6) if mobile(e) else (contenu(e) - 5 * 20) // 6
    rangee(e, MINIS, l_carte, 130 if mobile(e) else 110)
    pied(e, T, PIED)


def actualites(e):
    m = marge(e)
    entete_radio(e)
    fil(e, "Accueil", "Actualités")
    e.texte("Toutes les actualités", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 64
    x = m
    for k, rubrique in enumerate(("Toutes", "Politique", "Société", "Économie", "Justice", "Culture", "Sport")):
        lo, _ = e.instance("Onglet/Actif" if k == 0 else "Onglet/Inactif", x, e.y, nom=f"Onglet {rubrique}", libelle=rubrique)
        x += lo + 8
    e.y += 44
    e.rect("Trait onglets", m, e.y, contenu(e), 1, GRIS["trait"])
    e.y += 32
    articles = [UNE] + BREVES + [(r, t, d, i) for r, t, d, i in MAGAZINES[:3]] + [MINIS[0], MINIS[1]]
    cols = colonnes(e, 3)
    lc = (contenu(e) - (cols - 1) * 24) // cols
    h_rangee = 0
    y = e.y
    for i, art in enumerate(articles):
        if i and i % cols == 0:
            y += h_rangee + 32
            h_rangee = 0
        h_rangee = max(h_rangee, carte_article(e, m + (i % cols) * (lc + 24), y, lc, art, 200 if mobile(e) else 220))
    e.y = y + h_rangee
    pagination(e, TERRE, pages=5)
    pied(e, T, PIED)


def episode(e):
    m = marge(e)
    entete_radio(e)
    rubrique, titre, date, image = MAGAZINES[0]
    # Bandeau de l'épisode
    debut = len(e.elements)
    y0 = e.y
    e.y += 24
    e.y += e.instance("Fil d'Ariane/Fil d'Ariane", m, e.y, etapes=["Magazines", rubrique] if mobile(e) else ["Accueil", "Magazines", rubrique,
                                                                                                         "Épisode"])[1] + 24
    if mobile(e):
        e.image("Visuel épisode", m, e.y, contenu(e), 220, img("radio-tuira", image), rayon=8)
        e.y += 244
        x, l = m, contenu(e)
    else:
        e.image("Visuel épisode", m, e.y, 480, 320, img("radio-tuira", image), rayon=8)
        x, l = m + 528, contenu(e) - 528
    y = e.y + (0 if mobile(e) else 24)
    y += e.texte(rubrique, x, y, l, 16, 700, OCRE) + 8
    y += e.texte(titre, x, y, l, 26 if mobile(e) else 38, 800, "#FFFFFF", interligne=1.15) + 16
    y += e.texte(f"{date} · 26 min · présenté par Aïcha Mbeki", x, y, l, 15, 400, "#D6D3D1") + 24
    for k, (icone, lib) in enumerate((("download", "Télécharger"), ("share-2", "Partager"))):
        bouton(e, lib, x + k * 172, y, "#FFFFFF", contour=True, icone=icone, l=160)
    y += 44
    e.y = max(y, e.y + (0 if mobile(e) else 320)) + 40
    e.elements.insert(debut, {"t": "rect", "nom": "Fond épisode", "x": 0, "y": y0, "l": e.largeur, "h": e.y - y0, "c": NUIT, "r": 0, "b": None,
                              "o": 1})
    # Lecteur audio
    e.y += 32
    hl = 120 if mobile(e) else 96
    e.rect("Lecteur audio", m, e.y, contenu(e), hl, "#FFFFFF", rayon=12, bordure=GRIS["trait"])
    bouton_lecture(e, m + 24, e.y + 24, 48, TERRE, "#FFFFFF")
    xb = m + 96
    lb = contenu(e) - 96 - (24 if mobile(e) else 200)
    e.rect("Piste", xb, e.y + 46, lb, 6, GRIS["trait"], rayon=3)
    e.rect("Progression", xb, e.y + 46, round(lb * 0.46), 6, TERRE, rayon=3)
    e.rect("Curseur", xb + round(lb * 0.46) - 8, e.y + 41, 16, 16, TERRE, rayon=8)
    e.texte("12:04", xb, e.y + 62, 80, 13, 600, GRIS["doux"])
    e.texte("26:30", xb + lb - 80, e.y + 62, 80, 13, 600, GRIS["doux"], "right")
    if mobile(e):
        e.texte("Vitesse 1×", xb, e.y + 88, 120, 13, 700, GRIS["texte"])
    else:
        e.texte("Vitesse 1×", m + contenu(e) - 176, e.y + 38, 90, 14, 700, GRIS["texte"])
        e.instance("Bouton icône/Fantôme", m + contenu(e) - 68, e.y + 26, nom="Télécharger l'épisode", nom_icone="download")
    e.y += hl
    # Résumé et chapitres
    e.y += 48
    lc = contenu(e) if mobile(e) else contenu(e) - 440
    y = e.y
    y += e.texte("Dans cet épisode", m, y, lc, 24, 800, GRIS["texte"]) + 16
    y += e.texte("Stress, horaires décalés, isolement : la santé mentale au travail reste un sujet tabou. Une psychologue et deux "
                 "délégués du personnel racontent ce qui a changé dans leur entreprise, et ce que chacun peut demander à son employeur.",
                 m, y, lc, 17, 400, GRIS["texte"], interligne=1.5) + 32
    y += e.texte("Chapitres", m, y, lc, 20, 800, GRIS["texte"]) + 12
    for temps, chapitre in (("00:00", "Introduction"), ("03:15", "Témoignage : travailler de nuit à l'hôpital"),
                            ("11:40", "L'avis de la psychologue"), ("19:05", "Ce que dit le code du travail"), ("24:30", "Vos questions")):
        e.rect(f"Chapitre {chapitre}", m, y, lc, 52, GRIS["fond"], rayon=8)
        e.texte(temps, m + 16, y + 15, 60, 15, 700, TERRE)
        e.texte(chapitre, m + 88, y + 15, lc - 104, 15, 600, GRIS["texte"])
        y += 60
    # Colonne : transcription et retour des auditeurs
    if mobile(e):
        xc, yc, lcol = m, y + 24, contenu(e)
    else:
        xc, yc, lcol = m + contenu(e) - 400, e.y, 400
    e.rect("Écrire à la rédaction", xc, yc, lcol, 236, GRIS["fond"], rayon=12)
    e.icone("message-circle", xc + 24, yc + 24, 28, TERRE)
    e.texte("Une question pour nos invités ?", xc + 24, yc + 68, lcol - 48, 18, 800, GRIS["texte"])
    e.texte("Écrivez à la rédaction : vos questions sont lues dans l'émission suivante.", xc + 24, yc + 100, lcol - 48, 15, 400, GRIS["doux"])
    bouton(e, "Écrire à la rédaction", xc + 24, yc + 168, TERRE, l=lcol - 48)
    e.y = max(y, yc + 236)
    # Autres épisodes
    titre_section(e, "Écouter aussi", y_marge=64)
    l_carte = round(contenu(e) * 0.8) if mobile(e) else (contenu(e) - 3 * 20) // 4
    rangee(e, MAGAZINES[1:], l_carte, 170)
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Actualités", ecrans(actualites)), ("Épisode", ecrans(episode))]
