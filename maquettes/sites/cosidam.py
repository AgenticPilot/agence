"""Cosidam : site carrière d'un distributeur de pièces et de services après-vente automobile (fictif)."""
from composants import GRIS, barre_tri, bouton, champ, contenu, entete, facettes, fil, grille, hero, img, marge, mobile, pagination, pied, titre_section
from maquette import Ecran

NOM = "Cosidam"
CHARTE = "cosidam"
PETROLE, CORAIL, NUIT = "#0E5E6F", "#FF8A3D", "#0B2E3A"
T = {"nom": "COSIDAM", "logo": PETROLE, "primaire": PETROLE, "accent": CORAIL, "sur_accent": "#111827", "voile": "#0B2E3A", "pied": NUIT}
LIENS = ["Cosidam", "Nos valeurs", "Nos métiers", "Votre carrière"]
PIED = [("Présentation", ["Cosidam", "Nos valeurs", "Nos métiers", "Votre carrière"]),
        ("Rubriques", ["Postuler", "Actualités", "Candidature spontanée"]),
        ("Contact", ["12 allée des Marronniers", "92100 Ville-Fictive", "recrutement@cosidam.invalid"])]
VALEURS = [("Devenez acteur de l'après-vente de demain", "Cosidam", PETROLE),
           ("Relevez des défis portés par le collectif", "Nos valeurs", CORAIL),
           ("Exprimez vos talents dans un cadre stimulant", "Votre carrière", NUIT)]
METIERS = [("Commercial terrain", "metier-commercial"), ("Animation réseau", "metier-animation"), ("Atelier et technique", "metier-atelier"),
           ("Pièces et accessoires", "metier-pieces"), ("Logistique", "metier-logistique"), ("Informatique", "metier-informatique")]
OFFRES = [("Conseiller technico-commercial F/H", "Grand Est", "CDI", "Commercial", "il y a 2 jours"),
          ("Animateur réseau de réparateurs F/H", "Île-de-France", "CDI", "Animation réseau", "il y a 4 jours"),
          ("Magasinier cariste F/H", "Bretagne", "CDD 6 mois", "Logistique", "il y a 6 jours"),
          ("Chef de produit pièces de carrosserie F/H", "Auvergne-Rhône-Alpes", "CDI", "Marketing", "il y a 1 semaine"),
          ("Alternant assistant commercial F/H", "Hauts-de-France", "Alternance", "Commercial", "il y a 1 semaine"),
          ("Développeur d'applications métier F/H", "Île-de-France", "CDI", "Informatique", "il y a 2 semaines")]
ACTUS = [("Index égalité femmes-hommes : 94/100", "12 octobre 2026", "actu-equipe"),
         ("Notre réseau franchit le cap des 1 000 garages partenaires", "28 septembre 2026", "actu-garage"),
         ("Cosidam recrute 40 jeunes diplômés cette année", "9 septembre 2026", "actu-planning"),
         ("Formation : l'école des métiers de l'après-vente ouvre ses portes", "2 septembre 2026", "actu-outils")]
TONS_CONTRAT = {"CDI": "Succès", "CDD 6 mois": "Info", "Alternance": "Avertissement"}


def entete_cosidam(e):
    y = e.y
    entete(e, T, LIENS, ())
    if not mobile(e):
        bouton(e, "Postulez", e.largeur - marge(e) - 132, y + 18, CORAIL, "#111827", l=132)


def ligne_offre(e, x, y, l, offre, detail=False):
    """Une offre en ligne : titre, région, contrat et date ; detail=True ajoute le métier et le bouton (page des offres).
    La hauteur suit le titre (deux lignes en mobile). Renvoie la hauteur."""
    titre, region, contrat, metier, date = offre
    debut = len(e.elements)
    e.rect("Pastille", x + 20, y + 22, 40, 40, PETROLE, rayon=20)
    e.icone("car", x + 30, y + 32, 20, "#FFFFFF")
    lt = l - 100 if mobile(e) else l - 420
    yt = y + 20 + e.texte(titre, x + 76, y + 20, lt, 17, 700, GRIS["texte"]) + 8
    meta = f"{region} · {metier}" if detail else region
    e.icone("map-pin", x + 76, yt + 1, 16, GRIS["doux"])
    yt += e.texte(meta, x + 98, yt, lt - 22, 14, 400, GRIS["doux"])
    if mobile(e):
        yt += 14
        e.instance(f"Badge/{TONS_CONTRAT.get(contrat, 'Succès')}", x + 76, yt, nom=f"Badge {contrat}", libelle=contrat)
        e.texte(f"Publiée {date}", x + 176, yt + 3, l - 196, 13, 400, GRIS["doux"])
        yt += 24
    else:
        e.instance(f"Badge/{TONS_CONTRAT.get(contrat, 'Succès')}", x + l - 330, y + 22, nom=f"Badge {contrat}", libelle=contrat)
        e.texte(f"Publiée {date}", x + l - 330, y + 54, 160, 13, 400, GRIS["doux"])
        if detail:
            bouton(e, "Voir l'offre", x + l - 152, y + 34, PETROLE, contour=True, l=132)
    h = max(yt - y + 22, 112 if detail and not mobile(e) else 84)
    e.elements.insert(debut, {"t": "rect", "nom": f"Offre {titre}", "x": x, "y": y, "l": l, "h": h, "c": "#FFFFFF",
                              "r": 10 if detail else 0, "b": GRIS["trait"], "o": 1})
    return h


def accueil(e):
    m = marge(e)
    entete_cosidam(e)
    hero(e, T, img("cosidam", "hero-equipe"), "Bienvenue chez Cosidam",
         "Distributeur de pièces et de services après-vente automobile : 500 collaborateurs, un réseau de 1 000 garages.",
         "Voir nos offres", "Nos métiers", h=480 if mobile(e) else 600, reserve=0 if mobile(e) else 150)
    # Trois cartes valeurs, posées sur le bas du visuel en desktop
    if mobile(e):
        for titre, lien, fond in VALEURS:
            e.rect(f"Valeur {titre}", 0, e.y, e.largeur, 150, fond)
            e.texte(titre, m, e.y + 24, contenu(e), 20, 800, "#FFFFFF")
            bouton(e, lien, m, e.y + 90, "#FFFFFF", fond, petit=True)
            e.y += 150
    else:
        l = e.largeur // 3
        for k, (titre, lien, fond) in enumerate(VALEURS):
            x = k * l
            e.rect(f"Valeur {titre}", x, e.y - 150, l + (e.largeur - 3 * l if k == 2 else 0), 190, fond)
            e.texte(titre, x + 40, e.y - 120, l - 80, 22, 800, "#FFFFFF")
            bouton(e, lien, x + l - 40 - 150, e.y - 4, "#FFFFFF", fond, petit=True, l=150)
        e.y += 40
    # Présentation
    e.y += 64
    if mobile(e):
        e.image("Photo équipe", m, e.y, contenu(e), 220, img("cosidam", "presentation"), rayon=8)
        e.y += 244
        lt = contenu(e)
        x = m
    else:
        e.image("Photo équipe", m + contenu(e) // 2 + 24, e.y, contenu(e) // 2 - 24, 400, img("cosidam", "presentation"), rayon=8)
        lt = contenu(e) // 2 - 48
        x = m
    y = e.y + (0 if mobile(e) else 40)
    y += e.texte("Cosidam est le référent de l'après-vente automobile pour tout un réseau de garages indépendants.", x, y, lt,
                 22 if mobile(e) else 28, 700, GRIS["texte"], interligne=1.2) + 20
    y += e.texte("Nos 500 collaborateurs vendent, livrent et accompagnent chaque jour plus de 1 000 réparateurs. Une école de vente "
                 "reconnue, un management de proximité et de vraies perspectives d'évolution : c'est ici que votre parcours s'accélère.",
                 x, y, lt, 16, 400, GRIS["doux"]) + 24
    y += e.texte("Prêt à rejoindre une aventure professionnelle et humaine ?", x, y, lt, 17, 700, GRIS["texte"])
    e.y = max(y, e.y + (0 if mobile(e) else 400))
    # Métiers
    e.y += 72
    debut = e.y
    if mobile(e):
        hauteur = 900
    else:
        hauteur = 560
    e.rect("Fond métiers", 0, debut, e.largeur, hauteur, GRIS["fond"])
    y = debut + 56
    lt = contenu(e) if mobile(e) else 380
    y += e.texte("Découvrez les métiers de Cosidam", m, y, lt, 26 if mobile(e) else 34, 800, GRIS["texte"], interligne=1.15) + 16
    y += e.texte("Vente, animation de réseau, logistique, marketing, informatique : à vous de trouver le métier qui vous ressemble.",
                 m, y, lt, 16, 400, GRIS["doux"]) + 24
    bouton(e, "Tous nos métiers", m, y, NUIT, l=200)
    if mobile(e):
        x0, y0, cols, lc, hc = m, y + 76, 2, (contenu(e) - 12) // 2, 170
    else:
        x0, y0, cols, hc = m + 460, debut + 56, 3, 210
        lc = (contenu(e) - 460 - 2 * 16) // 3
    for i, (titre, image) in enumerate(METIERS):
        x, yc = x0 + (i % cols) * (lc + (12 if mobile(e) else 16)), y0 + (i // cols) * (hc + (12 if mobile(e) else 16))
        e.image(f"Métier {titre}", x, yc, lc, hc, img("cosidam", image), rayon=8)
        e.rect(f"Voile {titre}", x, yc + hc - 52, lc, 52, NUIT, rayon=8, opacite=0.75)
        e.texte(titre, x + 14, yc + hc - 38, lc - 28, 15, 700, "#FFFFFF")
    e.y = debut + hauteur
    # Offres du moment
    e.y += 72
    if mobile(e):
        e.texte("Offres du moment", m, e.y, contenu(e), 26, 800, GRIS["texte"])
        e.y += 52
        for o in OFFRES[:3]:
            e.y += ligne_offre(e, m, e.y, contenu(e), o)
        e.y += 24
        bouton(e, "Toutes nos offres", m, e.y, PETROLE, contour=True, l=contenu(e))
        e.y += 44
    else:
        e.texte("Offres du moment", m, e.y, 360, 34, 800, GRIS["texte"])
        e.texte("Nous recherchons en permanence de nouveaux talents pour accompagner la transformation de l'après-vente.",
                m, e.y + 60, 340, 16, 400, GRIS["doux"])
        bouton(e, "Toutes nos offres", m, e.y + 160, PETROLE, contour=True, l=200)
        x, l = m + 440, contenu(e) - 440
        y = e.y
        for o in OFFRES[:3]:
            y += ligne_offre(e, x, y, l, o)
        e.y = y
    # Actualités
    titre_section(e, "Actualités", "Toute l'actualité", y_marge=80)

    def carte_actu(e, x, y, l, i):
        titre, date, image = ACTUS[i]
        e.image(f"Actualité {titre}", x, y, l, 200, img("cosidam", image), rayon=8)
        e.texte(date, x, y + 216, l, 13, 400, GRIS["doux"])
        e.texte(titre, x, y + 240, l, 17, 700, GRIS["texte"])
    grille(e, 4, 4, carte_actu, 300, colonnes_mobile=1, ecart=24)
    pied(e, T, PIED)


def offres(e):
    m = marge(e)
    entete_cosidam(e)
    fil(e, "Accueil", "Votre carrière", "Nos offres")
    e.texte("Nos offres d'emploi", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, GRIS["texte"])
    e.y += 60 if mobile(e) else 68
    groupes = [("Métier", ["Tous (38)", "Commercial (14)", "Logistique (9)", "Animation réseau (6)", "Informatique (5)"]),
               ("Région", ["Toutes", "Île-de-France", "Grand Est", "Bretagne", "Hauts-de-France"]),
               ("Contrat", ["CDI", "CDD", "Alternance", "Stage"]),
               ("Expérience", ["Débutant accepté", "2 à 5 ans", "Plus de 5 ans"])]
    if mobile(e):
        e.instance("Champ/Texte sans libellé", m, e.y, nom="Recherche offre", libelle="Métier, mot-clé…", l=contenu(e))
        e.y += 60
        demi = (contenu(e) - 12) // 2
        bouton(e, "Filtrer (1)", m, e.y, PETROLE, l=demi)
        bouton(e, "Trier", m + demi + 12, e.y, PETROLE, l=demi, contour=True)
        e.y += 64
        e.texte("38 offres", m, e.y, contenu(e), 16, 600, GRIS["texte"])
        e.y += 36
        for o in OFFRES:
            e.y += ligne_offre(e, m, e.y, contenu(e), o, detail=True) + 12
    else:
        lf = 280
        hf = facettes(e, m, e.y, lf, groupes, PETROLE, {"Tous (38)", "Toutes", "CDI"})
        x, l, y = m + lf + 40, contenu(e) - lf - 40, e.y
        e.instance("Champ/Texte sans libellé", x, y, nom="Recherche offre", libelle="Métier, mot-clé…", l=l - 180)
        bouton(e, "Rechercher", x + l - 164, y, PETROLE, l=164, icone="search")
        y += 72
        y += barre_tri(e, x, y, l, "38 offres · CDI")
        for o in OFFRES:
            y += ligne_offre(e, x, y, l, o, detail=True) + 16
        e.y = max(y, e.y + hf)
    pagination(e, PETROLE, pages=3)
    # Candidature spontanée
    e.y += 56
    h = 260 if mobile(e) else 180
    e.rect("Candidature spontanée", m, e.y, contenu(e), h, PETROLE, rayon=12)
    lt = contenu(e) - 48 if mobile(e) else 640
    e.texte("Vous ne trouvez pas l'offre qui vous correspond ?", m + 24 + (0 if mobile(e) else 16), e.y + 32, lt, 22 if mobile(e) else 26, 800,
            "#FFFFFF")
    e.texte("Envoyez-nous une candidature spontanée : nous la gardons six mois.", m + 24 + (0 if mobile(e) else 16), e.y + (110 if mobile(e) else 80),
            lt, 16, 400, "#D6ECEF")
    if mobile(e):
        bouton(e, "Candidature spontanée", m + 24, e.y + h - 72, CORAIL, "#111827", l=contenu(e) - 48)
    else:
        bouton(e, "Candidature spontanée", m + contenu(e) - 280, e.y + 68, CORAIL, "#111827", l=240)
    e.y += h
    pied(e, T, PIED)


def fiche_offre(e):
    m = marge(e)
    entete_cosidam(e)
    titre, region, contrat, metier, date = OFFRES[0]
    fil(e, "Accueil", "Nos offres", titre)
    lc = contenu(e) if mobile(e) else contenu(e) - 440
    y = e.y
    e.instance("Badge/Succès", m, y, nom="Badge CDI", libelle=contrat)
    e.instance("Badge/Neutre", m + 64, y, nom="Badge métier", libelle=metier)
    y += 40
    y += e.texte(titre, m, y, lc, 28 if mobile(e) else 38, 800, GRIS["texte"], interligne=1.15) + 20
    for k, (icone, txt) in enumerate((("map-pin", f"{region} · secteur Metz, Nancy, Reims"), ("briefcase", "Temps plein · statut agent de maîtrise"),
                                      ("clock", f"Publiée {date} · prise de poste dès que possible"))):
        e.icone(icone, m, y + 2, 18, PETROLE)
        y += e.texte(txt, m + 28, y, lc - 28, 16, 400, GRIS["doux"]) + 10
    y += 24
    sections = [("Votre mission", ["Développer un portefeuille de 120 garages indépendants sur votre secteur.",
                                   "Conseiller vos clients sur les pièces, les équipements d'atelier et les offres de formation.",
                                   "Négocier les accords annuels et suivre vos objectifs avec votre responsable régional."]),
                ("Votre profil", ["Formation commerciale ou technique automobile (bac +2 minimum).",
                                  "Première expérience de la vente terrain, idéalement dans l'après-vente.",
                                  "Permis B indispensable : vous passez quatre jours par semaine chez vos clients."]),
                ("Ce que nous offrons", ["Fixe de 32 à 36 k€ selon profil, variable mensuel et véhicule de fonction.",
                                         "Parcours d'intégration de trois semaines dans notre école de vente.",
                                         "Mutuelle, intéressement, tickets restaurant et télétravail le vendredi."])]
    for titre_s, puces in sections:
        y += e.texte(titre_s, m, y, lc, 22, 800, GRIS["texte"]) + 14
        for p in puces:
            e.icone("check", m, y + 2, 18, CORAIL)
            y += e.texte(p, m + 30, y, lc - 30, 16, 400, GRIS["texte"]) + 10
        y += 20
    # Témoignage
    hc = 300 if mobile(e) else 180
    e.rect("Témoignage", m, y, lc, hc, GRIS["fond"], rayon=12)
    if mobile(e):
        e.image("Photo témoin", m + 20, y + 20, 64, 64, img("cosidam", "temoignage"), rayon=32)
        e.icone("quote", m + 100, y + 30, 24, CORAIL)
        e.texte("« J'ai commencé en alternance il y a six ans. Aujourd'hui j'anime le Grand Est et je forme les nouveaux arrivants. »",
                m + 20, y + 100, lc - 40, 16, 400, GRIS["texte"])
        e.texte("Martine L., responsable régionale", m + 20, y + hc - 44, lc - 40, 14, 700, GRIS["doux"])
    else:
        e.image("Photo témoin", m + 28, y + 28, 124, 124, img("cosidam", "temoignage"), rayon=62)
        e.icone("quote", m + 180, y + 30, 24, CORAIL)
        e.texte("« J'ai commencé en alternance il y a six ans. Aujourd'hui j'anime le Grand Est et je forme les nouveaux arrivants. »",
                m + 180, y + 64, lc - 220, 17, 400, GRIS["texte"])
        e.texte("Martine L., responsable régionale", m + 180, y + 130, lc - 220, 14, 700, GRIS["doux"])
    y += hc
    # Formulaire de candidature
    if mobile(e):
        xf, yf, lf = m, y + 40, contenu(e)
    else:
        xf, yf, lf = m + contenu(e) - 400, e.y, 400
    pad = 24
    debut = len(e.elements)
    yy = yf + pad
    yy += e.texte("Postulez à cette offre", xf + pad, yy, lf - 2 * pad, 22, 800, GRIS["texte"]) + 6
    yy += e.texte("Réponse sous 10 jours ouvrés.", xf + pad, yy, lf - 2 * pad, 14, 400, GRIS["doux"]) + 20
    demi = (lf - 2 * pad - 12) // 2
    champ(e, "Prénom", xf + pad, yy, demi, "Camille")
    yy += champ(e, "Nom", xf + pad + demi + 12, yy, demi, "Durand") + 16
    yy += champ(e, "Adresse e-mail", xf + pad, yy, lf - 2 * pad, "camille.durand@exemple.fr") + 16
    yy += champ(e, "Téléphone", xf + pad, yy, lf - 2 * pad, "06 12 34 56 78") + 16
    e.texte("CV (PDF, 5 Mo maximum)", xf + pad, yy, lf - 2 * pad, 14, 600, GRIS["texte"])
    yy += 26
    e.rect("Dépôt du CV", xf + pad, yy, lf - 2 * pad, 84, GRIS["fond"], rayon=8, bordure=GRIS["trait"])
    e.icone("download", xf + lf // 2 - 12, yy + 16, 24, PETROLE)
    e.texte("Glissez votre fichier ou parcourez", xf + pad, yy + 48, lf - 2 * pad, 14, 600, PETROLE, "center")
    yy += 100
    yy += e.instance("Champ/Zone de texte", xf + pad, yy, nom="Champ message", libelle="Message (facultatif)", valeur="", l=lf - 2 * pad)[1] + 16
    yy += e.instance("Case à cocher/Non cochée", xf + pad, yy, nom="Case consentement",
                     libelle="J'accepte que mes données soient traitées")[1] + 16
    bouton(e, "Envoyer ma candidature", xf + pad, yy, CORAIL, "#111827", l=lf - 2 * pad)
    yy += 44 + pad
    e.elements.insert(debut, {"t": "rect", "nom": "Formulaire de candidature", "x": xf, "y": yf, "l": lf, "h": yy - yf, "c": "#FFFFFF", "r": 12,
                              "b": GRIS["trait"], "o": 1})
    e.y = max(y, yy)
    # Offres similaires
    titre_section(e, "Offres similaires", y_marge=72)

    for i in (1, 4, 3):
        e.y += ligne_offre(e, m, e.y, contenu(e), OFFRES[i]) + 12
    pied(e, T, PIED)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440), Ecran("Tablette", 768), Ecran("Mobile", 390)]
        for e in liste:
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Nos offres", ecrans(offres)), ("Fiche offre", ecrans(fiche_offre))]
