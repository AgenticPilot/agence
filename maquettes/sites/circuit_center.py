"""Circuit Center : stages de pilotage et expériences sur circuit (fictif)."""
import calendar

from composants import (barre_tri, bouton, contenu, facettes, fil, grille, hero, img, marge, mobile, pagination, pied,
                        puces_filtres, titre_section)
from maquette import Ecran

NOM = "Circuit Center"
CHARTE = "circuit-center"
NOIR, ROUGE, BLANC = "#0E0E10", "#E10600", "#FFFFFF"
TEXTE, DOUX, TRAIT, SURFACE, ETEINT = BLANC, "#A3A3A3", "#2A2A2A", "#1A1A1D", "#6E6E73"
T = {"nom": "CIRCUIT CENTER", "logo": ROUGE, "primaire": NOIR, "accent": ROUGE, "sur_accent": BLANC, "voile": NOIR, "pied": SURFACE,
     "bandeau": "Bons cadeaux valables 18 mois · 4 circuits en France · Encadrement par des pilotes moniteurs diplômés"}
LIENS = ["Expériences", "Circuits", "Calendrier", "Bons cadeaux", "Entreprises"]
PIED = [("Expériences", ["Pilotage et drift", "Baptêmes", "Karting", "Rallye"]),
        ("Circuit Center", ["Nos circuits", "L'atelier", "Nos moniteurs", "Recrutement"]),
        ("Aide", ["Questions fréquentes", "Utiliser un bon cadeau", "Conditions de report", "Contact"])]
EXPERIENCES = [("Stage Drift Initiation", "Demi-journée", "Circuit des Garrigues", "dès 249 €", "drift", "Drift"),
               ("Karting Endurance 2 h", "2 heures", "Piste de Saint-Aubrac", "dès 89 €", "karting", "Karting"),
               ("Pilotage GT Classique", "6 à 12 tours", "Autodrome du Val de Loue", "dès 289 €", "classique", "Pilotage"),
               ("Baptême passager", "3 tours", "Circuit des Garrigues", "dès 119 €", "bapteme", "Baptême"),
               ("Rallye découverte", "Journée", "Routes fermées des Causses", "dès 389 €", "rallye", "Rallye"),
               ("Track day nocturne", "Soirée", "Circuit de Montrevel", "dès 189 €", "trackday", "Pilotage"),
               ("Coaching individuel", "2 heures", "Autodrome du Val de Loue", "dès 349 €", "casque", "Pilotage"),
               ("Club propriétaires", "Journée", "Circuit de Montrevel", "dès 159 €", "paddock", "Track day"),
               ("Atelier mécanique", "Demi-journée", "Atelier Circuit Center, Garrigues", "dès 129 €", "filet", "Atelier")]
H_CARTE = 428


COULEURS = {"texte": TEXTE, "doux": DOUX, "trait": TRAIT, "fond": SURFACE, "surface": SURFACE}


def fond(e, nom, x, y, l, couleur, **kw):
    """Rectangle posé avant son contenu, hauteur fixée après coup."""
    e.rect(nom, x, y, l, 0, couleur, **kw)
    return e.elements[-1]


def entete(e):
    m = marge(e)
    if not mobile(e):
        e.rect("Bandeau info", 0, e.y, e.largeur, 36, ROUGE)
        e.texte(T["bandeau"], m, e.y + 9, contenu(e), 14, 600, BLANC)
        e.y += 36
    h = 64 if mobile(e) else 80
    e.rect("En-tête", 0, e.y, e.largeur, h, NOIR, bordure=TRAIT)
    e.rect("Logo trait", m, e.y + h // 2 - 14, 8, 28, ROUGE)
    e.texte("CIRCUIT CENTER", m + 18, e.y + (16 if mobile(e) else 24), 260, 26, 800, BLANC)
    if mobile(e):
        e.instance("Bouton icône/Fantôme", e.largeur - m - 44, e.y + 10, nom="Bouton Menu", nom_icone="menu")
    else:
        x = m + 300
        for lien in LIENS:
            e.texte(lien, x, e.y + 29, 200, 16, 600, BLANC)
            x += len(lien) * 8 + 36
        bouton(e, "Réserver", e.largeur - m - 120, e.y + 16, ROUGE, l=120)
        e.texte("Mon compte", e.largeur - m - 250, e.y + 29, 110, 16, 400, BLANC)
    e.y += h


def lettre(e, titre, texte):
    """Bandeau d'inscription à la lettre, sur fond rouge."""
    e.y += 72
    m = marge(e)
    bloc = fond(e, "Newsletter", 0, e.y, e.largeur, ROUGE)
    y0 = e.y
    l = contenu(e) if mobile(e) else 560
    y = e.y + 40
    y += e.texte(titre, m, y, l, 24 if mobile(e) else 28, 800, BLANC, interligne=1.15) + 10
    y += e.texte(texte, m, y, l, 16 if mobile(e) else 17, 400, BLANC) + 24
    if mobile(e):
        y += e.instance("Champ/Texte sans libellé", m, y, nom="Champ e-mail", libelle="Votre adresse e-mail", l=contenu(e))[1] + 12
        bouton(e, "S'inscrire", m, y, NOIR, l=contenu(e))
        y += 44 + 40
    else:
        e.instance("Champ/Texte sans libellé", e.largeur - m - 520, y0 + 76, nom="Champ e-mail", libelle="Votre adresse e-mail", l=360)
        bouton(e, "S'inscrire", e.largeur - m - 144, y0 + 76, NOIR, l=144)
        y = max(y + 16, y0 + 200)
    bloc["h"] = y - y0
    e.y = y
    e.fin_newsletter = e.y


def pied_circuit(e):
    debut = len(e.elements)
    pied(e, T, PIED)
    if mobile(e):
        cadre, ajout = e.elements[debut], 136
        for el in e.elements[debut + 1:]:
            if el["y"] >= cadre["y"] + cadre["h"] - 72:
                el["y"] += ajout
        cadre["h"] += ajout
        e.y += ajout
        m, y = marge(e), cadre["y"] + 300
        e.texte("Service client du lundi au samedi, 9 h – 18 h", m, y, contenu(e), 14, 400, "#B8BCC6")
        e.texte("04 90 00 00 00", m, y + 24, contenu(e), 20, 800, BLANC)
        for k, (reseau, icone) in enumerate((("Instagram", "camera"), ("YouTube", "circle-play"), ("LinkedIn", "linkedin"), ("Partager", "share-2"))):
            e.instance("Bouton icône/Contour", m + k * 52, y + 72, nom=f"Réseau {reseau}", nom_icone=icone)


def carte_experience(e, x, y, l, i):
    nom, duree, circuit, prix, image, type_ = EXPERIENCES[i % len(EXPERIENCES)]
    e.rect(f"Carte {nom}", x, y, l, H_CARTE, SURFACE, rayon=8, bordure=TRAIT)
    e.image(f"Photo {nom}", x, y, l, 230, img("circuit-center", image), rayon=8)
    e.instance("Badge/Neutre", x + 12, y + 12, nom=f"Badge {type_}", libelle=type_.upper())
    yt = y + 248
    yt += e.texte(nom, x + 20, yt, l - 40, 21, 800, TEXTE) + 8
    yt += e.texte(f"Durée : {duree}", x + 20, yt, l - 40, 15, 400, DOUX) + 2
    e.texte(circuit, x + 20, yt, l - 40, 15, 400, DOUX)
    e.rect("Séparateur", x + 20, y + 344, l - 40, 1, TRAIT)
    e.texte(prix, x + 20, y + 366, 150, 24, 800, ROUGE)
    bouton(e, "Découvrir", x + l - 130, y + 358, ROUGE, l=110, contour=True)


def accueil(e):
    entete(e)
    m = marge(e)
    hero(e, T, img("circuit-center", "drift"), "Prenez le volant, on s'occupe du reste",
         "Pilotage, drift, baptêmes et rallye sur quatre circuits en France, encadrés par des moniteurs diplômés.",
         "Voir les expériences", "Offrir un bon cadeau", reserve=60)
    # Diaporama : points, compteur et flèches posés sur le visuel
    y = e.y - 44
    x = m
    for k in range(4):
        l = 32 if k == 0 else 10
        e.rect(f"Point diaporama {k + 1}", x, y, l, 10, ROUGE if k == 0 else BLANC, rayon=5, opacite=1 if k == 0 else 0.6)
        x += l + 10
    if not mobile(e):
        e.texte("01 / 04", m + 110, y - 5, 80, 15, 700, BLANC)
        for k, (sens, icone) in enumerate((("précédente", "chevron-left"), ("suivante", "chevron-right"))):
            e.instance("Bouton icône/Contour", e.largeur - m - 96 + k * 52, y - 28, nom=f"Diapositive {sens}", nom_icone=icone)
    # Expériences
    titre_section(e, "Nos expériences sur circuit", "Les 24 expériences")
    if mobile(e):
        grille(e, 3, 3, carte_experience, H_CARTE, ecart=16)
        e.y += 24
        bouton(e, "Voir les 24 expériences", m, e.y, ROUGE, l=contenu(e), contour=True)
        e.y += 48
    else:
        grille(e, 6, 3, carte_experience, H_CARTE)
    # Prochaines sessions
    titre_section(e, "Prochaines dates de session", "Tout le calendrier")
    sessions = [("24", "OCT", "SAM", "Stage Drift Initiation", "Circuit des Garrigues (30)", "6 places restantes", "249 €", False),
                ("31", "OCT", "SAM", "Track day nocturne", "Circuit de Montrevel (01)", "Plus que 2 places", "189 €", True),
                ("7", "NOV", "SAM", "Pilotage GT Classique", "Autodrome du Val de Loue (25)", "11 places restantes", "289 €", False),
                ("14", "NOV", "SAM", "Rallye découverte", "Routes fermées des Causses (48)", "8 places restantes", "389 €", False)]
    for jour, mois, sem, nom, lieu, places, prix, urgent in sessions:
        h = 180 if mobile(e) else 104
        e.rect(f"Session {nom}", m, e.y, contenu(e), h, SURFACE, rayon=8, bordure=TRAIT)
        e.rect("Date", m + 16, e.y + 16, 72, 72, NOIR, rayon=6, bordure=TRAIT)
        e.texte(sem, m + 16, e.y + 22, 72, 11, 700, "#B8BCC6", "center")
        e.texte(jour, m + 16, e.y + 34, 72, 28, 800, BLANC, "center")
        e.texte(mois, m + 16, e.y + 68, 72, 12, 700, ROUGE, "center")
        badge_places = "Badge/Erreur" if urgent else "Badge/Succès"
        if mobile(e):
            e.texte(nom, m + 104, e.y + 18, contenu(e) - 120, 18, 800, TEXTE)
            e.texte(lieu, m + 104, e.y + 44, contenu(e) - 120, 14, 400, DOUX)
            e.instance(badge_places, m + 104, e.y + 68, nom="Places restantes", libelle=places)
            e.texte(prix, m + 16, e.y + 116, 120, 22, 800, TEXTE)
            bouton(e, "Réserver", m + contenu(e) - 136, e.y + 104, ROUGE, l=120)
        else:
            e.texte(nom, m + 112, e.y + 24, 420, 20, 800, TEXTE)
            e.texte(lieu, m + 112, e.y + 56, 420, 15, 400, DOUX)
            e.instance(badge_places, m + 600, e.y + 40, nom="Places restantes", libelle=places)
            e.texte("par pilote", m + 860, e.y + 30, 140, 13, 400, DOUX)
            e.texte(prix, m + 860, e.y + 48, 140, 24, 800, TEXTE)
            bouton(e, "Réserver", m + contenu(e) - 156, e.y + 28, ROUGE, l=132)
        e.y += h + 12
    e.y -= 12
    # Coulisses de l'atelier
    e.y += 72
    bloc = fond(e, "Bloc coulisses", 0, e.y, e.largeur, SURFACE)
    y0 = e.y
    if mobile(e):
        e.image("Photo atelier", m, e.y + 40, contenu(e), 220, img("circuit-center", "soudure"), rayon=8)
        x, l, y = m, contenu(e), e.y + 288
    else:
        e.image("Photo atelier", m, e.y + 72, 560, 400, img("circuit-center", "soudure"), rayon=8)
        x, l, y = m + 620, contenu(e) - 620, e.y + 96
    y += e.texte("DANS LES COULISSES", x, y, l, 14, 700, ROUGE) + 12
    y += e.texte("Nos voitures sortent de notre propre atelier", x, y, l, 26 if mobile(e) else 36, 800, BLANC, interligne=1.15) + 16
    y += e.texte("Onze mécaniciens préparent, contrôlent et réparent chaque véhicule entre deux sessions : pneus, freins et "
                 "arceaux sont vérifiés avant chaque départ en piste.", x, y, l, 16 if mobile(e) else 18, 400, "#B8BCC6") + 32
    chiffres = [("40", "véhicules préparés sur place"), ("11", "mécaniciens à temps plein"), ("18 000", "stagiaires accueillis en 2025")]
    lc = l // 3
    for k, (n, lib) in enumerate(chiffres):
        e.texte(n, x + k * lc, y, lc - 12, 28 if mobile(e) else 40, 800, BLANC)
        e.texte(lib, x + k * lc, y + (40 if mobile(e) else 54), lc - 12, 13 if mobile(e) else 15, 400, "#B8BCC6")
    y += 110 if mobile(e) else 116
    bouton(e, "Visiter l'atelier", x, y, ROUGE, l=contenu(e) if mobile(e) else None)
    y += 48 + (40 if mobile(e) else 0)
    bloc["h"] = max(y, y0 + 544) - y0 if not mobile(e) else y - y0
    e.y = y0 + bloc["h"]
    # Galerie
    titre_section(e, "En piste cette saison", "Toute la galerie")
    photos = ["paddock", "karting", "filet", "cabine", "compteur", "casque"]
    if mobile(e):
        e.image("Photo galerie 1", m, e.y, contenu(e), 220, img("circuit-center", photos[0]), rayon=8)
        e.y += 232
        lp = (contenu(e) - 12) // 2
        for k, p in enumerate(photos[1:5]):
            e.image(f"Photo galerie {k + 2}", m + (k % 2) * (lp + 12), e.y + (k // 2) * 142, lp, 130, img("circuit-center", p), rayon=8)
        e.y += 272
    else:
        lg = (contenu(e) - 24) // 2
        e.image("Photo galerie 1", m, e.y, lg, 432, img("circuit-center", photos[0]), rayon=8)
        lp = (lg - 24) // 2
        for k, p in enumerate(photos[1:5]):
            e.image(f"Photo galerie {k + 2}", m + lg + 24 + (k % 2) * (lp + 24), e.y + (k // 2) * 228, lp, 204, img("circuit-center", p), rayon=8)
        e.y += 432
    lettre(e, "Les nouvelles dates en avant-première", "Une lettre par mois, ouverture des sessions 48 h avant tout le monde.")
    pied_circuit(e)


def listing(e):
    entete(e)
    fil(e, "Accueil", "Expériences")
    m = marge(e)
    e.texte("Toutes nos expériences", m, e.y, contenu(e), 30 if mobile(e) else 40, 800, TEXTE)
    e.y += 48 if mobile(e) else 60
    e.y += e.texte("Du baptême passager à la journée complète de pilotage, sur quatre circuits en France.", m, e.y, contenu(e),
                   16 if mobile(e) else 18, 400, DOUX) + 32
    groupes = [("Type d'expérience", ["Pilotage (9)", "Drift (4)", "Baptême (5)", "Karting (3)", "Rallye (3)"]),
               ("Durée", ["Moins de 2 heures", "Demi-journée", "Journée complète"]),
               ("Circuit", ["Circuit des Garrigues", "Autodrome du Val de Loue", "Circuit de Montrevel", "Piste de Saint-Aubrac"]),
               ("Prix par pilote", ["Moins de 150 €", "150 à 300 €", "Plus de 300 €"])]
    if mobile(e):
        demi = (contenu(e) - 12) // 2
        bouton(e, "Filtrer (2)", m, e.y, ROUGE, l=demi)
        bouton(e, "Trier", m + demi + 12, e.y, ROUGE, l=demi, contour=True)
        e.y += 64
        e.y += puces_filtres(e, m, e.y, ["Pilotage", "Demi-journée"], ROUGE)
        e.texte("9 expériences", m, e.y, contenu(e), 16, 600, TEXTE)
        e.y += 36
        grille(e, 4, 1, carte_experience, H_CARTE, ecart=16, colonnes_tablette=2)
    else:
        lf = 280
        facettes(e, m, e.y, lf, groupes, ROUGE, {"Pilotage (9)", "Demi-journée"})
        x, l, y = m + lf + 40, contenu(e) - lf - 40, e.y
        y += barre_tri(e, x, y, l, "9 expériences", NOIR)
        y += puces_filtres(e, x, y, ["Pilotage", "Demi-journée"], ROUGE)
        cols, ecart = 3, 24
        lc = (l - (cols - 1) * ecart) // cols
        for i in range(9):
            carte_experience(e, x + (i % cols) * (lc + ecart), y + (i // cols) * (H_CARTE + ecart), lc, i)
        e.y = y + 3 * (H_CARTE + ecart) - ecart
    pagination(e, NOIR, 3)
    pied_circuit(e)


def stepper(e, x, y, valeur):
    for k, (action, icone) in enumerate((("Retirer", "minus"), ("Ajouter", "plus"))):
        e.instance("Bouton icône/Contour", x + k * 88, y, nom=f"{action} un participant", nom_icone=icone, petit=True)
    e.texte(str(valeur), x + 36, y + 7, 52, 18, 800, TEXTE, "center")


def reservation(e, x, y, l):
    """Panneau de réservation (calendrier, créneaux, participants, récapitulatif). Renvoie la hauteur."""
    y0 = y
    cadre = fond(e, "Panneau réservation", x, y, l, SURFACE, rayon=10, bordure=TRAIT)
    p = 24 if l > 360 else 16
    xi, li = x + p, l - 2 * p
    y += 24
    y += e.texte("Réserver votre session", xi, y, li, 22, 800, TEXTE) + 16
    # Formule
    lf = (li - 12) // 2
    for k, (f, pr) in enumerate((("6 tours", "289 €"), ("12 tours", "489 €"))):
        actif = k == 0
        e.rect(f"Formule {f}", xi + k * (lf + 12), y, lf, 56, ROUGE if actif else NOIR, rayon=6, bordure=None if actif else ETEINT)
        e.texte(f, xi + k * (lf + 12), y + 8, lf, 15, 700, BLANC, "center")
        e.texte(pr + " / pilote", xi + k * (lf + 12), y + 30, lf, 13, 400, BLANC if actif else DOUX, "center")
    y += 80
    # Calendrier
    e.instance("Bouton icône/Fantôme", xi - 12, y - 10, nom="Mois précédent", nom_icone="chevron-left")
    e.texte("Novembre 2026", xi, y + 2, li, 18, 800, TEXTE, "center")
    e.instance("Bouton icône/Fantôme", xi + li - 32, y - 10, nom="Mois suivant", nom_icone="chevron-right")
    y += 40
    cw = li // 7
    for k, j in enumerate("LMMJVSD"):
        e.texte(j, xi + k * cw, y, cw, 13, 700, DOUX, "center")
    y += 28
    dispo, choisi = {7, 8, 14, 21, 22, 28}, 14
    for r, semaine in enumerate(calendar.Calendar().monthdayscalendar(2026, 11)):
        for k, jour in enumerate(semaine):
            if not jour:
                continue
            cx, cy = xi + k * cw + 2, y + r * 44
            if jour == choisi:
                e.rect(f"Jour {jour}", cx, cy, cw - 4, 40, ROUGE, rayon=6)
            elif jour in dispo:
                e.rect(f"Jour {jour}", cx, cy, cw - 4, 40, "#FDE7E6", rayon=6)
            couleur = BLANC if jour == choisi else ROUGE if jour in dispo else ETEINT
            e.texte(str(jour), cx, cy + 10, cw - 4, 15, 700 if jour in dispo else 400, couleur, "center")
    y += len(calendar.Calendar().monthdayscalendar(2026, 11)) * 44 + 8
    e.rect("Légende disponible", xi, y + 3, 14, 14, "#FDE7E6", rayon=3)
    e.texte("Disponible", xi + 22, y, 120, 14, 400, DOUX)
    e.rect("Légende sélection", xi + 130, y + 3, 14, 14, ROUGE, rayon=3)
    e.texte("Votre date", xi + 152, y, 120, 14, 400, DOUX)
    y += 40
    # Créneaux
    e.rect("Séparateur créneaux", xi, y, li, 1, TRAIT)
    y += 20
    y += e.texte("Créneaux du samedi 14 novembre", xi, y, li, 16, 700, TEXTE) + 12
    lc = (li - 12) // 2
    creneaux = [("09:00 · 4 places", "libre"), ("11:00 · 2 places", "choisi"), ("14:00 · complet", "complet"), ("16:30 · 6 places", "libre")]
    for k, (c, etat) in enumerate(creneaux):
        cx, cy = xi + (k % 2) * (lc + 12), y + (k // 2) * 52
        e.rect(f"Créneau {c}", cx, cy, lc, 44, ROUGE if etat == "choisi" else NOIR, rayon=6, bordure=ETEINT if etat == "libre" else None)
        e.texte(c, cx, cy + 12, lc, 15, 700 if etat != "complet" else 400, ETEINT if etat == "complet" else BLANC, "center")
    y += 2 * 52 + 12
    # Participants
    e.rect("Séparateur participants", xi, y, li, 1, TRAIT)
    y += 20
    for nom, detail, n in (("Pilotes", "289 € par pilote", 2), ("Accompagnateurs", "25 € · paddock et déjeuner", 1)):
        e.texte(nom, xi, y, li - 140, 16, 700, TEXTE)
        e.texte(detail, xi, y + 22, li - 140, 13, 400, DOUX)
        stepper(e, xi + li - 124, y + 2, n)
        y += 60
    # Récapitulatif
    y += 4
    recap = fond(e, "Récapitulatif", xi, y, li, NOIR, rayon=8)
    yr = y
    y += 16
    for lib, val in (("2 pilotes × 289 €", "578 €"), ("1 accompagnateur × 25 €", "25 €")):
        e.texte(lib, xi + 16, y, li - 120, 15, 400, TEXTE)
        e.texte(val, xi + li - 116, y, 100, 15, 700, TEXTE, "right")
        y += 28
    e.rect("Ligne total", xi + 16, y + 2, li - 32, 1, TRAIT)
    y += 14
    e.texte("Total", xi + 16, y + 4, 120, 18, 800, TEXTE)
    e.texte("603 €", xi + li - 136, y, 120, 26, 800, ROUGE, "right")
    y += 48
    recap["h"] = y - yr
    y += 20
    bouton(e, "Réserver ce créneau", xi, y, ROUGE, l=li)
    y += 64
    y += e.texte("Aucun paiement à cette étape : vous confirmez à la page suivante. Report gratuit jusqu'à 7 jours avant la session.",
                 xi, y, li, 13, 400, DOUX, interligne=1.45) + 24
    cadre["h"] = y - y0
    return y - y0


def description(e, x, y, l):
    titre = 22 if mobile(e) else 26
    y += e.texte("L'expérience", x, y, l, titre, 800, TEXTE) + 14
    y += e.texte("Au volant d'une GT des années 1970 restaurée dans notre atelier, vous enchaînez les courbes de l'Autodrome du Val "
                 "de Loue, un tracé de 3,2 km réputé pour son grand virage relevé. Un moniteur vous accompagne en double commande du "
                 "briefing jusqu'au dernier tour.", x, y, l, 17, 400, TEXTE, interligne=1.55) + 36
    y += e.texte("Au programme", x, y, l, titre, 800, TEXTE) + 18
    etapes = [("08:30", "Accueil au paddock et remise de l'équipement"), ("09:00", "Briefing technique et trajectoires en salle"),
              ("09:45", "Tour de reconnaissance en voiture moniteur"), ("10:15", "Vos tours chronométrés en GT classique"),
              ("11:30", "Débriefing vidéo et remise du diplôme")]
    for k, (heure, quoi) in enumerate(etapes):
        e.rect(f"Repère {heure}", x, y + 4, 12, 12, ROUGE if k == 0 else ETEINT, rayon=6)
        e.texte(heure, x + 28, y, 60, 15, 700, ROUGE)
        pas = max(52, e.texte(quoi, x + 92, y, l - 92, 16, 400, TEXTE) + 22)
        if k < len(etapes) - 1:
            e.rect("Fil programme", x + 5, y + 18, 2, pas - 16, TRAIT)
        y += pas
    y += 20
    y += e.texte("Inclus dans la formule", x, y, l, titre, 800, TEXTE) + 16
    inclus = ["Casque, cagoule et gants", "Briefing et moniteur en double commande", "Vidéo embarquée de votre session",
              "Diplôme et temps au tour", "Assurance circuit"]
    cols = 1 if mobile(e) else 2
    lc = l // cols
    for k, i in enumerate(inclus):
        cx, cy = x + (k % cols) * lc, y + (k // cols) * 36
        e.icone("circle-check", cx, cy + 1, 20, ROUGE)
        e.texte(i, cx + 32, cy, lc - 40, 16, 400, TEXTE)
    y += ((len(inclus) + cols - 1) // cols) * 36 + 28
    infos = fond(e, "Infos pratiques", x, y, l, SURFACE, rayon=8)
    yi = y
    y += 24
    y += e.texte("Bon à savoir", x + 24, y, l - 48, 18, 800, TEXTE) + 10
    y += e.texte("Dès 18 ans, permis B depuis un an.\nTenue confortable, semelles fines.\n"
                 "Session maintenue sous la pluie, reportée en cas d'alerte météo.", x + 24, y, l - 48, 15, 400, TEXTE,
                 interligne=1.7) + 24
    infos["h"] = y - yi
    return y


def fiche(e):
    entete(e)
    fil(e, "Accueil", "Expériences", "Pilotage", "Pilotage GT Classique")
    m = marge(e)
    e.y += e.instance("Badge/Neutre", m, e.y, nom="Badge Pilotage", libelle="PILOTAGE")[1] + 16
    e.y += e.texte("Pilotage GT Classique", m, e.y, contenu(e), 30 if mobile(e) else 44, 800, TEXTE, interligne=1.1) + 12
    meta = ("★ 4,8 (312 avis)\nAutodrome du Val de Loue (25) · Demi-journée" if mobile(e) else
            "★ 4,8 (312 avis)  ·  Autodrome du Val de Loue (25)  ·  Demi-journée  ·  6 ou 12 tours")
    e.y += e.texte(meta, m, e.y, contenu(e), 15 if mobile(e) else 17, 400, DOUX) + 28
    l_gal = contenu(e) if mobile(e) else 760
    h_img = 240 if mobile(e) else 440
    e.image("Photo principale", m, e.y, l_gal, h_img, img("circuit-center", "classique"), rayon=10)
    yv = e.y + h_img + 12
    lv = (l_gal - 36) // 4
    for k, v in enumerate(["classique", "compteur", "cabine", "paddock"]):
        e.image(f"Vignette {k + 1}", m + k * (lv + 12), yv, lv, 60 if mobile(e) else 96, img("circuit-center", v), rayon=6)
        if k == 0:
            e.rect("Vignette active", m, yv, lv, 60 if mobile(e) else 96, ROUGE, rayon=6, opacite=0.25)
    fin_gal = yv + (60 if mobile(e) else 96)
    if mobile(e):
        y = fin_gal + 24
        y += reservation(e, m, y, contenu(e)) + 40
        e.y = description(e, m, y, contenu(e))
    else:
        h_panneau = reservation(e, m + 800, e.y, contenu(e) - 800)
        fin_desc = description(e, m, fin_gal + 48, l_gal)
        e.y = max(e.y + h_panneau, fin_desc)
    titre_section(e, "Vous aimerez aussi", "Toutes les expériences")
    grille(e, 3, 3, lambda e, x, y, l, i: carte_experience(e, x, y, l, i + 3), H_CARTE, defilement=True)
    pied_circuit(e)


def pages():
    def ecrans(f):
        liste = [Ecran("Desktop", 1440, NOIR), Ecran("Tablette", 768, NOIR), Ecran("Mobile", 390, NOIR)]
        for e in liste:
            e.couleurs = COULEURS
            f(e)
        return liste
    return [("Accueil", ecrans(accueil)), ("Listing expériences", ecrans(listing)), ("Fiche expérience", ecrans(fiche))]
