"""Oraki : groupe de sport automobile et d'ingénierie (fictif). Fond noir, typographie éditoriale, animations au scroll annotées."""
from composants import img as _img
from maquette import Ecran, police

NOM = "Oraki"
CHARTE = "oraki"
NOIR, BLANC, ORANGE = "#0A0A0A", "#FFFFFF", "#FF5A1F"
DOUX, TRAIT, SURFACE = "#A3A3A3", "#262626", "#141414"
NOTE, NOTE_BORD, TOILE = "#FFF4C2", "#D9B200", "#E8E9EA"
LIENS = ["Le groupe", "Écurie", "Ingénierie", "Événements", "Expériences", "Actualités"]
COURBE = "cubic-bezier(0.22, 0.61, 0.35, 1)"


def img(nom):
    return _img("oraki", nom)


def mobile(e):
    return e.largeur < 1024


def marge(e):
    return 24 if mobile(e) else 120


def contenu(e):
    return e.largeur - 2 * marge(e)


def texte(e, txt, x, y, l, taille=16, graisse=400, couleur=BLANC, align="left", interligne=1.3):
    return e.texte(txt, x, y, l, taille, graisse, couleur, align, interligne)


def fond(e, nom, x, y, l, couleur, **kw):
    """Rectangle posé avant son contenu, hauteur fixée après coup."""
    e.rect(nom, x, y, l, 0, couleur, **kw)
    return e.elements[-1]


def largeur_txt(txt, taille, graisse=700):
    return round(police(graisse, taille).getlength(txt))


def note(e, titre, debut, items):
    """Mémorise une annotation d'animation pour la section qui commence à `debut` (fin = position courante)."""
    e.notes.append({"titre": titre, "debut": debut, "fin": e.y, "items": items})


def lien_fleche(e, txt, x, y, couleur=BLANC):
    l = largeur_txt(txt, 16)
    texte(e, txt, x, y, l + 4, 16, 700, couleur)
    e.icone("arrow-right", x + l + 10, y + 1, 20, ORANGE)
    e.rect(f"Soulignement {txt}", x, y + 28, l + 30, 1, couleur, opacite=0.4)
    return l + 30


def bouton(e, txt, x, y, plein=True, l=None):
    """Copie du composant Bouton : Primaire (orange de la charte) ou Contour blanc."""
    params = {"libelle": txt, **({"l": l} if l else {})}
    if plein:
        return e.instance("Bouton/Primaire", x, y, nom=f"Bouton {txt}", **params)[0]
    return e.instance("Bouton/Contour", x, y, nom=f"Bouton {txt}", fond_impose=BLANC, texte_impose=BLANC, **params)[0]


def entete_section(e, numero, libelle, x=None, y=None):
    x = marge(e) if x is None else x
    y = e.y if y is None else y
    texte(e, numero, x, y, 32, 14, 700, ORANGE)
    e.rect("Trait section", x + 32, y + 9, 48, 1, ORANGE)
    texte(e, libelle.upper(), x + 96, y, 400, 14, 700, BLANC)
    return 20


# ---------- En-tête et pied ----------

def entete(e, transparent=False):
    m, h = marge(e), 72 if mobile(e) else 88
    if not transparent:
        e.rect("En-tête", 0, 0, e.largeur, h, NOIR)
        e.rect("Filet en-tête", 0, h - 1, e.largeur, 1, TRAIT)
    e.rect("Logo carré", m, h // 2 - 7, 14, 14, ORANGE)
    texte(e, "ORAKI", m + 24, h // 2 - 16, 160, 26, 700, BLANC)
    if mobile(e):
        e.instance("Bouton icône/Fantôme", e.largeur - m - 44, h // 2 - 22, nom="Bouton Menu", nom_icone="menu")
        return h
    x = m + 210
    for lien in LIENS:
        texte(e, lien, x, h // 2 - 10, 160, 15, 700, BLANC)
        x += largeur_txt(lien, 15) + 32
    bouton(e, "Contact", e.largeur - m - 124, h // 2 - 22, plein=False, l=124)
    texte(e, "FR · EN", e.largeur - m - 210, h // 2 - 10, 70, 15, 700, DOUX)
    return h


def pied(e):
    m, L, mob = marge(e), contenu(e), mobile(e)
    e.y += 0
    e.rect("Filet pied", 0, e.y, e.largeur, 1, TRAIT)
    y = e.y + (56 if mob else 96)
    colonnes = [("Activités", ["Écurie d'endurance", "Ingénierie et prototypes", "Événements", "Expériences de pilotage"]),
                ("Le groupe", ["Notre histoire", "Nos sites", "Recrutement", "Espace presse"]),
                ("Contact", ["Parc des Essais", "1 rue du Banc-Moteur", "contact@oraki.example", "+33 0 00 00 00 00"])]
    if mob:
        e.rect("Logo carré pied", m, y + 9, 14, 14, ORANGE)
        texte(e, "ORAKI", m + 24, y, 200, 26, 700, BLANC)
        y += 44
        y += texte(e, "Groupe de sport automobile et d'ingénierie.", m, y, L, 16, 400, DOUX) + 40
        for titre, liens in colonnes:
            texte(e, titre.upper(), m, y, L, 13, 700, ORANGE)
            y += 32
            for l in liens:
                texte(e, l, m, y, L, 16, 400, BLANC)
                y += 30
            y += 24
    else:
        e.rect("Logo carré pied", m, y + 9, 14, 14, ORANGE)
        texte(e, "ORAKI", m + 24, y, 200, 26, 700, BLANC)
        texte(e, "Groupe de sport automobile\net d'ingénierie.", m, y + 48, 300, 18, 400, DOUX, interligne=1.5)
        for k, (titre, liens) in enumerate(colonnes):
            x = m + 420 + k * 270
            texte(e, titre.upper(), x, y + 4, 240, 13, 700, ORANGE)
            for j, l in enumerate(liens):
                texte(e, l, x, y + 40 + j * 32, 260, 16, 400, BLANC)
        y += 40 + 4 * 32 + 40
    for k, (reseau, ic) in enumerate((("Instagram", "camera"), ("LinkedIn", "linkedin"), ("YouTube", "circle-play"))):
        e.instance("Bouton icône/Contour", m + k * 56, y, nom=f"Réseau {reseau}", nom_icone=ic)
    y += 44 + (40 if mob else 56)
    taille = 120 if mob else 300
    texte(e, "ORAKI", m - (4 if mob else 12), y, L + 40, taille, 700, "#1A1A1A", interligne=1.0)
    y += taille + 16
    e.rect("Filet mentions", m, y, L, 1, TRAIT)
    y += 24
    mentions = "© 2026 Groupe Oraki · Mentions légales · Confidentialité · Cookies · Accessibilité : partiellement conforme"
    y += texte(e, mentions, m, y, L, 14, 400, DOUX, interligne=1.5) + (32 if mob else 40)
    e.y = y


# ---------- Blocs partagés ----------

def appel(e):
    """Grand appel à l'action plein cadre."""
    m, L, mob = marge(e), contenu(e), mobile(e)
    debut = e.y
    h = 600 if mob else 640
    e.image("Visuel appel", 0, e.y, e.largeur, h, img("route"))
    e.rect("Voile appel", 0, e.y, e.largeur, h, NOIR, opacite=0.72)
    taille = 44 if mob else 88
    titre = "Parlons de votre\nprochain départ"
    ht = round(2 * taille * 1.05)
    hs = texte(e, "Programme d'endurance, prototype sur mesure, événement ou stage : une équipe vous répond sous 48 heures.",
                 0, 0, L if mob else 620, 17 if mob else 20, 400, DOUX, "center", interligne=1.5)
    e.elements.pop()
    bloc = ht + 28 + hs + 40 + (44 * 2 + 12 if mob else 44)
    y = e.y + (h - bloc) // 2
    texte(e, titre, m, y, L, taille, 700, BLANC, "center", interligne=1.05)
    lt = largeur_txt("prochain départ", taille)
    e.rect("Soulignement appel", (e.largeur - lt) // 2, y + ht + 4, lt, 6 if mob else 8, ORANGE)
    y += ht + 28
    y += texte(e, "Programme d'endurance, prototype sur mesure, événement ou stage : une équipe vous répond sous 48 heures.",
                 (e.largeur - (L if mob else 620)) // 2, y, L if mob else 620, 17 if mob else 20, 400, "#D4D4D4", "center",
                 interligne=1.5) + 40
    if mob:
        bouton(e, "Nous écrire", m, y, l=L)
        bouton(e, "Voir les projets", m, y + 56, plein=False, l=L)
    else:
        bouton(e, "Nous écrire", e.largeur // 2 - 212, y, l=200)
        bouton(e, "Voir les projets", e.largeur // 2 + 12, y, plein=False, l=200)
    e.y += h
    note(e, "Appel final — soulignement tracé", debut, [
        ("Déclencheur", "entrée du titre dans la fenêtre à 20 %"),
        ("Effet", "titre en révélation de masque, puis soulignement orange tracé de gauche à droite (largeur 0 → 100 %) ; "
                  "fond en parallaxe légère (−24 → +24 px)"),
        ("Durée", "0,6 s le titre, 0,6 s le trait"),
        ("Courbe", COURBE),
        ("Décalage", "trait à +0,3 s, boutons en fondu à +0,6 s"),
        ("Mouvement réduit", "trait et titre affichés d'emblée, fond fixe")])


# ---------- Accueil ----------

def accueil(e):
    m, L, mob = marge(e), contenu(e), mobile(e)
    h = 760 if mob else 880
    e.image("Vidéo hero (image d'attente)", 0, 0, e.largeur, h, img("nuit"))
    e.rect("Voile hero", 0, 0, e.largeur, h, NOIR, opacite=0.55)
    he = entete(e, transparent=True)
    e.y = he
    note(e, "En-tête — masqué au défilement", 0, [
        ("Déclencheur", "sens du défilement, au-delà de 120 px"),
        ("Effet", "descente : l'en-tête sort par le haut (translation −100 %) ; remontée : il revient avec un fond noir opaque"),
        ("Durée", "0,3 s"), ("Courbe", COURBE),
        ("Mouvement réduit", "en-tête toujours visible, sans translation")])
    taille = 52 if mob else 116
    lignes = ["L'endurance", "se construit", "à l'atelier."]
    ht = round(len(lignes) * taille * 1.0)
    y_titre = h - (176 if mob else 168) - ht
    texte(e, "GROUPE DE SPORT AUTOMOBILE ET D'INGÉNIERIE", m, y_titre - 44, L, 13 if mob else 15, 700, ORANGE)
    texte(e, "\n".join(lignes), m, y_titre, L, taille, 700, BLANC, interligne=1.0)
    x_mot = m + largeur_txt("à l'", taille)
    e.rect("Soulignement atelier", x_mot, y_titre + 2 * taille + round(taille * 0.92), largeur_txt("atelier", taille), 6 if mob else 10, ORANGE)
    y_bas = h - (88 if mob else 72)
    e.icone("arrow-down", m, y_bas, 20, BLANC)
    texte(e, "Défiler", m + 30, y_bas, 120, 15, 700, BLANC)
    xb = e.largeur - m - 52
    e.instance("Bouton icône/Contour", xb + 8, y_bas - 12, nom="Mettre la vidéo en pause", nom_icone="pause")
    if not mob:
        texte(e, "Film de saison · 0:42 en boucle, sans son", xb - 340, y_bas, 320, 15, 400, "#D4D4D4", "right")
    e.y = h
    note(e, "Hero vidéo — apparition au chargement", he, [
        ("Déclencheur", "chargement de la page (transition d'entrée de page)"),
        ("Effet", "vidéo en fondu depuis le noir ; titre révélé ligne par ligne par masque (translation de 100 % à 0 sous un "
                  "cadre qui masque le débordement), soulignement tracé ensuite"),
        ("Durée", "0,8 s par ligne, 0,6 s le trait"), ("Courbe", COURBE),
        ("Décalage", "0,12 s entre lignes ; trait à +0,5 s ; « Défiler » à +1,2 s"),
        ("Vidéo", "lecture automatique muette, en boucle, bouton pause toujours visible (critère RGAA 4.10)"),
        ("Mouvement réduit", "pas de lecture automatique : image d'attente fixe, titre et trait affichés directement")])

    # 01 Manifeste
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "01", "Manifeste") + (32 if mob else 56)
    e.y += texte(e, "Nous dessinons, fabriquons et faisons courir nos propres prototypes. La même équipe passe de la soufflerie "
                   "au muret des stands, et c'est ce qui nous rend rapides.", m, e.y, L if mob else 1080,
                   28 if mob else 54, 700, BLANC, interligne=1.15) + (32 if mob else 56)
    p1 = ("Né d'une écurie de passionnés, le groupe réunit aujourd'hui quatre métiers sous un même toit : la course, "
          "l'ingénierie, l'événementiel et la transmission du pilotage.")
    p2 = ("Chaque saison de course nourrit nos bureaux d'études ; chaque prototype livré nourrit les expériences que nous "
          "proposons au public. Une boucle courte, sans intermédiaire.")
    if mob:
        e.y += texte(e, p1, m, e.y, L, 17, 400, DOUX, interligne=1.6) + 16
        e.y += texte(e, p2, m, e.y, L, 17, 400, DOUX, interligne=1.6) + 32
    else:
        h1 = texte(e, p1, m + 480, e.y, 340, 18, 400, DOUX, interligne=1.6)
        h2 = texte(e, p2, m + 860, e.y, 340, 18, 400, DOUX, interligne=1.6)
        e.y += max(h1, h2) + 40
    lien_fleche(e, "Découvrir le groupe", m + (0 if mob else 480), e.y)
    e.y += 30
    note(e, "01 Manifeste — révélation de masque", debut, [
        ("Déclencheur", "entrée de la section dans la fenêtre à 20 %"),
        ("Effet", "déclaration révélée ligne par ligne (masque, translation 100 % → 0), paragraphes en fondu + translation de 32 px"),
        ("Durée", "0,6 s"), ("Courbe", COURBE),
        ("Décalage", "0,08 s entre lignes ; paragraphes à +0,6 s puis +0,72 s ; lien à +0,9 s"),
        ("Mouvement réduit", "apparition directe, sans translation ni masque")])

    # 02 Pôles
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "02", "Nos pôles") + 24
    e.y += texte(e, "Quatre métiers,\nune même exigence", m, e.y, L if mob else 800, 34 if mob else 64, 700, BLANC, interligne=1.05)
    if not mob:
        lien_fleche(e, "Tous nos pôles", m + L - 160, e.y - 30)
    e.y += 40 if mob else 64
    poles = [("Écurie d'endurance", "Deux prototypes engagés en championnat, de la préparation hivernale au dernier relais de nuit.",
              "karting"),
             ("Ingénierie et prototypes", "Conception, simulation, fabrication carbone et essais : nous livrons des voitures prêtes à courir.",
              "prototype"),
             ("Événements", "Journées circuit, lancements et salons : nous concevons et faisons tourner l'événement de bout en bout.",
              "fumee"),
             ("Expériences de pilotage", "Stages, baptêmes et académie : le public prend le volant encadré par nos pilotes.", "drift")]
    if mob:
        for k, (titre, txt, im) in enumerate(poles):
            e.image(f"Photo {titre}", m, e.y, L, 240, img(im))
            y = e.y + 264
            texte(e, f"0{k + 1}", m, y, 40, 14, 700, ORANGE)
            y += 28
            y += texte(e, titre, m, y, L, 26, 700, BLANC, interligne=1.15) + 10
            y += texte(e, txt, m, y, L, 16, 400, DOUX, interligne=1.55) + 20
            lien_fleche(e, "Explorer", m, y)
            e.y = y + 30 + (56 if k < 3 else 0)
    else:
        lc = (L - 3 * 24) // 4
        fins = []
        for k, (titre, txt, im) in enumerate(poles):
            x = m + k * (lc + 24)
            e.image(f"Photo {titre}", x, e.y, lc, 400, img(im))
            y = e.y + 428
            texte(e, f"0{k + 1}", x, y, 40, 14, 700, ORANGE)
            y += 30
            y += texte(e, titre, x, y, lc, 26, 700, BLANC, interligne=1.15) + 12
            y += texte(e, txt, x, y, lc, 16, 400, DOUX, interligne=1.55) + 24
            fins.append(y)
        y = max(fins)
        for k in range(4):
            lien_fleche(e, "Explorer", m + k * (lc + 24), y)
        e.y = y + 30
    note(e, "02 Pôles — fondu + translation en cascade", debut, [
        ("Déclencheur", "entrée de la grille dans la fenêtre à 20 %"),
        ("Effet", "chaque carte : fondu (opacité 0 → 1) + translation verticale de 32 px ; l'image passe d'un zoom 1,08 à 1 dans son cadre"),
        ("Durée", "0,6 s (image : 1,2 s)"), ("Courbe", COURBE),
        ("Décalage", "0,12 s entre cartes, de gauche à droite ; sur mobile chaque carte se déclenche seule"),
        ("Survol", "image zoom 1,04 en 0,6 s, flèche décalée de 6 px"),
        ("Mouvement réduit", "cartes affichées directement, ni zoom ni translation")])

    # 03 Projets à la une
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "03", "Projets à la une") + (32 if mob else 64)
    projets = [("Constructeur · Prototype", "Prototype LMP-R 2026",
                "Châssis carbone, aérodynamique validée en soufflerie et 1 400 heures de simulation avant le premier tour de roue.",
                "soudure", "moteur"),
               ("Écurie · Endurance", "Une saison au muret des stands",
                "Huit manches, deux voitures et trente-deux mécaniciens en rotation : le récit d'une saison vécue de l'intérieur.",
                "etincelles", "cadrans"),
               ("Expériences · Formation", "L'académie jeunes pilotes",
                "Douze pilotes de 15 à 19 ans formés au karting puis à la monoplace, suivis par nos ingénieurs données.",
                "casque", "karting")]
    for k, (cat, titre, txt, grande, petite) in enumerate(projets):
        if mob:
            e.image(f"Grande image {titre}", m, e.y, L - 48, 300, img(grande))
            e.rect("Liseré petite image", L - 140 + m - 6, e.y + 200 - 6, 152, 182, NOIR)
            e.image(f"Petite image {titre}", L - 140 + m, e.y + 200, 140, 170, img(petite))
            y = e.y + 400
            texte(e, f"0{k + 1} / 03", m, e.y + 316, 120, 14, 700, DOUX)
            y += texte(e, cat.upper(), m, y, L, 13, 700, ORANGE) + 12
            y += texte(e, titre, m, y, L, 30, 700, BLANC, interligne=1.1) + 14
            y += texte(e, txt, m, y, L, 16, 400, DOUX, interligne=1.55) + 24
            bouton(e, "Voir le projet", m, y, plein=False)
            e.y = y + 44 + (80 if k < 2 else 0)
        else:
            gauche = k % 2 == 0
            xg = m if gauche else m + L - 680
            xp = xg + 680 - 200 if gauche else xg - 80
            e.image(f"Grande image {titre}", xg, e.y, 680, 480, img(grande))
            e.rect("Liseré petite image", xp - 10, e.y + 300 - 10, 300, 340, NOIR)
            e.image(f"Petite image {titre}", xp, e.y + 300, 280, 320, img(petite))
            xt = m + 800 if gauche else m
            if not gauche:
                xt = m
            yt = e.y + 60
            texte(e, f"0{k + 1}", xt, yt, 60, 64, 700, "#3A3A3A", interligne=1.0)
            yt += 88
            yt += texte(e, cat.upper(), xt, yt, 400, 14, 700, ORANGE) + 14
            yt += texte(e, titre, xt, yt, 400 if gauche else 360, 44, 700, BLANC, interligne=1.1) + 18
            yt += texte(e, txt, xt, yt, 400 if gauche else 360, 17, 400, DOUX, interligne=1.6) + 32
            bouton(e, "Voir le projet", xt, yt, plein=False)
            e.y += 640 + (120 if k < 2 else 0)
    e.y += 56 if mob else 80
    bouton(e, "Tous les projets", m if mob else (e.largeur - 220) // 2, e.y, l=L if mob else 220)
    e.y += 44
    note(e, "03 Projets — parallaxe des images", debut, [
        ("Déclencheur", "position de défilement, tant que le projet est dans la fenêtre"),
        ("Effet", "grande image : translation −40 → +40 px (vitesse 0,85) ; petite image : +60 → −60 px (vitesse 1,15) ; "
                  "le texte entre en fondu + translation de 32 px à 20 % de visibilité"),
        ("Durée", "liée au défilement (parallaxe) ; 0,6 s pour le texte"), ("Courbe", f"linéaire (parallaxe) ; {COURBE} (texte)"),
        ("Décalage", "catégorie, titre, texte, bouton : 0,1 s entre chaque"),
        ("Mouvement réduit", "images fixes, texte affiché directement")])

    # 04 Chiffres
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "04", "En chiffres") + (32 if mob else 56)
    chiffres = [("27", "saisons d'endurance disputées"), ("140", "ingénieurs, mécaniciens et techniciens"),
                ("38", "prototypes conçus et livrés"), ("12 000", "pilotes accueillis chaque année")]
    cols = 2 if mob else 4
    lc = (L - (cols - 1) * 24) // cols
    hl = 0
    for k, (n, lib) in enumerate(chiffres):
        x, y = m + (k % cols) * (lc + 24), e.y + (k // cols) * (180 if mob else 0)
        e.rect(f"Filet chiffre {n}", x, y, lc, 1, "#3A3A3A")
        e.rect(f"Repère chiffre {n}", x, y, 32, 3, ORANGE)
        texte(e, n, x, y + 24, lc, 52 if mob else 96, 700, BLANC, interligne=1.0)
        hl = max(hl, texte(e, lib, x, y + (88 if mob else 136), lc, 15 if mob else 17, 400, DOUX, interligne=1.4))
    e.y += (180 + 88 + hl) if mob else 136 + hl
    note(e, "04 Chiffres — compteur qui défile", debut, [
        ("Déclencheur", "entrée de la rangée dans la fenêtre à 20 %, une seule fois"),
        ("Effet", "chaque nombre compte de 0 à sa valeur (entiers, espace des milliers conservée) ; le repère orange s'étire de 0 à 32 px"),
        ("Durée", "1,6 s"), ("Courbe", "cubic-bezier(0.16, 1, 0.3, 1), décélération forte"),
        ("Décalage", "0,15 s entre chiffres"),
        ("Accessibilité", "valeur finale dans le DOM dès le départ ; l'animation est décorative (aria-hidden sur le compteur)"),
        ("Mouvement réduit", "valeur finale affichée directement")])

    # 05 Actualités
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "05", "Actualités") + 24
    e.y += texte(e, "Les dernières nouvelles", m, e.y, L, 34 if mob else 64, 700, BLANC, interligne=1.05)
    if not mob:
        lien_fleche(e, "Toutes les actualités", m + L - 210, e.y - 30)
    e.y += 40 if mob else 64
    actus = [("08.10.2026", "Écurie", "Double podium à l'issue des 6 Heures de Montclar", "etincelles"),
             ("24.09.2026", "Ingénierie", "Notre nouvelle soufflerie entre en service", "turbine"),
             ("11.09.2026", "Expériences", "Les stages de pilotage 2027 sont ouverts", "engrenages")]
    if mob:
        for k, (date, cat, titre, im) in enumerate(actus):
            e.image(f"Photo {titre}", m, e.y, L, 220, img(im))
            y = e.y + 240
            y += texte(e, f"{date}  ·  {cat}", m, y, L, 14, 700, DOUX) + 10
            y += texte(e, titre, m, y, L, 22, 700, BLANC, interligne=1.2)
            e.y = y + (48 if k < 2 else 0)
        e.y += 40
        lien_fleche(e, "Toutes les actualités", m, e.y)
        e.y += 30
    else:
        lc = (L - 2 * 24) // 3
        fins = []
        for k, (date, cat, titre, im) in enumerate(actus):
            x = m + k * (lc + 24)
            e.image(f"Photo {titre}", x, e.y, lc, 280, img(im))
            y = e.y + 304
            y += texte(e, f"{date}  ·  {cat}", x, y, lc, 14, 700, DOUX) + 12
            y += texte(e, titre, x, y, lc, 26, 700, BLANC, interligne=1.2) + 20
            fins.append(y)
        for k in range(3):
            lien_fleche(e, "Lire", m + k * (lc + 24), max(fins))
        e.y = max(fins) + 30
    note(e, "05 Actualités — révélation des images", debut, [
        ("Déclencheur", "entrée de la grille dans la fenêtre à 20 %"),
        ("Effet", "image révélée par un masque qui s'ouvre de bas en haut (clip path : inset de 100 % à 0) ; méta et titre en fondu + "
                  "translation de 32 px"),
        ("Durée", "0,8 s le masque, 0,6 s le texte"), ("Courbe", COURBE),
        ("Décalage", "0,12 s entre cartes ; texte à +0,3 s de son image"),
        ("Mouvement réduit", "images et textes affichés directement")])

    # 06 Partenaires
    e.y += 96 if mob else 160
    debut = e.y
    e.y += entete_section(e, "06", "Partenaires") + 24
    e.y += texte(e, "Ils courent avec nous", m, e.y, L, 30 if mob else 44, 700, BLANC) + (32 if mob else 48)
    noms = ["VELTRA", "NORCAP", "AEROLIS", "KALTIS", "BRENNAN", "LUMIS"]
    cols = 2 if mob else 6
    lc = (L - (cols - 1) * 16) // cols
    for k, n in enumerate(noms):
        x, y = m + (k % cols) * (lc + 16), e.y + (k // cols) * 112
        e.rect(f"Partenaire {n}", x, y, lc, 96, SURFACE, bordure=TRAIT)
        texte(e, n, x, y + 34, lc, 20, 700, "#8C8C8C", "center")
    e.y += ((len(noms) + cols - 1) // cols) * 112 - 16
    note(e, "06 Partenaires — apparition en cascade", debut, [
        ("Déclencheur", "entrée de la grille dans la fenêtre à 20 %"),
        ("Effet", "chaque logo en fondu + translation de 32 px ; au survol le logo passe du gris au blanc"),
        ("Durée", "0,5 s (survol : 0,3 s)"), ("Courbe", COURBE),
        ("Décalage", "0,06 s entre logos, ligne par ligne"),
        ("Mouvement réduit", "logos affichés directement")])

    e.y += 96 if mob else 160
    appel(e)
    pied(e)


# ---------- Listing projets ----------

PROJETS = [("2026", "Prototypes", "Prototype LMP-R 2026",
            "Châssis carbone, aérodynamique validée en soufflerie et 1 400 heures de simulation avant le premier tour de roue.", "soudure"),
           ("2026", "Endurance", "Une saison au muret des stands",
            "Huit manches, deux voitures et trente-deux mécaniciens en rotation : le récit d'une saison de l'intérieur.", "karting"),
           ("2026", "Événements", "Oraki Racing Days",
            "Trois jours de démonstrations, de baptêmes et de visites du paddock, pensés pour les familles.", "fumee"),
           ("2025", "Prototypes", "Un banc moteur qui rejoue le circuit",
            "Un banc dynamique capable de reproduire un tour complet, mis au point avec nos motoristes.", "moteur"),
           ("2025", "Expériences", "L'académie jeunes pilotes",
            "Douze pilotes de 15 à 19 ans formés au karting puis à la monoplace, suivis par nos ingénieurs.", "casque"),
           ("2025", "Prototypes", "Restaurer un prototype de 1992",
            "Dix-huit mois de reconstruction à l'identique, des plans d'origine jusqu'au retour en piste.", "atelier")]


def carte_projet(e, x, y, l, h_img, p):
    annee, cat, titre, txt, im = p
    e.image(f"Photo {titre}", x, y, l, h_img, img(im))
    y += h_img + 24
    y += texte(e, f"{annee}  ·  {cat.upper()}", x, y, l, 13, 700, ORANGE) + 12
    y += texte(e, titre, x, y, l, 26 if mobile(e) else 34, 700, BLANC, interligne=1.1) + 12
    y += texte(e, txt, x, y, min(l, 520), 16, 400, DOUX, interligne=1.55) + 20
    lien_fleche(e, "Voir le projet", x, y)
    return y + 30


def listing(e):
    m, L, mob = marge(e), contenu(e), mobile(e)
    e.y = entete(e)
    debut = e.y
    e.y += 72 if mob else 120
    e.y += entete_section(e, "01", "Tous les projets") + 24
    titre_h = texte(e, "Ce que nous avons\nconstruit et couru", m, e.y, L if mob else 760, 44 if mob else 88, 700, BLANC, interligne=1.0)
    intro = "Prototypes, saisons d'endurance, événements et programmes de pilotage : vingt-quatre projets menés de bout en bout."
    if mob:
        e.y += titre_h + 24
        e.y += texte(e, intro, m, e.y, L, 17, 400, DOUX, interligne=1.6)
    else:
        hi = texte(e, intro, m + 820, e.y + titre_h - 87, 380, 18, 400, DOUX, interligne=1.6)
        e.elements.pop()
        texte(e, intro, m + 820, e.y + titre_h - hi, 380, 18, 400, DOUX, interligne=1.6)
        e.y += titre_h
    note(e, "Intro — révélation de masque au chargement", debut, [
        ("Déclencheur", "chargement de la page (transition d'entrée de page)"),
        ("Effet", "titre révélé ligne par ligne (masque, translation 100 % → 0), texte d'introduction en fondu + translation de 32 px"),
        ("Durée", "0,8 s par ligne, 0,6 s le texte"), ("Courbe", COURBE),
        ("Décalage", "0,12 s entre lignes ; texte à +0,6 s ; onglets à +0,8 s"),
        ("Mouvement réduit", "titre et texte affichés directement")])

    # Onglets de filtre
    e.y += 56 if mob else 96
    debut = e.y
    onglets = [("Tous", 24), ("Endurance", 8), ("Prototypes", 6), ("Événements", 5), ("Expériences", 5)]
    e.rect("Filet onglets", 0 if mob else m, e.y + 48, e.largeur if mob else L, 1, TRAIT)
    x = m
    for k, (o, n) in enumerate(onglets):
        x += e.instance("Onglet/Actif" if k == 0 else "Onglet/Inactif", x, e.y + 4, nom=f"Onglet {o}", libelle=f"{o} ({n})")[0] + (0 if mob else 8)
    if not mob:
        e.instance("Champ/Liste déroulante sans libellé", m + L - 240, e.y + 2, nom="Tri", libelle="Trier par", valeur="Les plus récents",
                   l=240, liste=True)
    e.y += 49
    if mob:
        e.y += 16
        e.instance("Champ/Liste déroulante sans libellé", m, e.y, nom="Tri", libelle="Trier par", valeur="Les plus récents", l=240, liste=True)
        e.y += 44
    note(e, "Onglets — indicateur glissant et filtrage", debut, [
        ("Déclencheur", "clic ou touche Entrée sur un onglet"),
        ("Effet", "l'indicateur orange glisse et s'ajuste à la largeur de l'onglet ; les cartes sortent en fondu puis les nouvelles "
                  "entrent en fondu + translation de 32 px"),
        ("Durée", "0,4 s l'indicateur, 0,2 s la sortie, 0,6 s l'entrée"), ("Courbe", "cubic-bezier(0.64, 0.04, 0.35, 1) (indicateur)"),
        ("Décalage", "0,08 s entre cartes entrantes"),
        ("Mobile", "onglets en défilement horizontal, l'onglet actif est ramené dans la vue"),
        ("Mouvement réduit", "indicateur déplacé sans glissement, cartes remplacées sans fondu")])

    # Grille
    e.y += 48 if mob else 80
    debut = e.y
    if mob:
        for k, p in enumerate(PROJETS):
            e.y = carte_projet(e, m, e.y, L, 260, p) + (56 if k < len(PROJETS) - 1 else 0)
    else:
        lc = (L - 48) // 2
        ys = [e.y, e.y + 200]
        for k, p in enumerate(PROJETS):
            c = k % 2
            ys[c] = carte_projet(e, m + c * (lc + 48), ys[c], lc, 460, p) + 96
        e.y = max(ys) - 96
    note(e, "Grille — fondu + translation en cascade", debut, [
        ("Déclencheur", "chaque rangée à son entrée dans la fenêtre à 20 %"),
        ("Effet", "carte en fondu + translation de 32 px ; image dézoomée de 1,06 à 1 ; colonne de droite décalée en parallaxe "
                  "légère (−48 → +48 px)"),
        ("Durée", "0,6 s (image : 1,2 s)"), ("Courbe", COURBE),
        ("Décalage", "0,15 s entre la carte de gauche et celle de droite"),
        ("Survol", "image zoom 1,04 en 0,6 s, titre souligné"),
        ("Mouvement réduit", "cartes fixes, affichées directement, colonne sans parallaxe")])

    # Charger plus
    e.y += 72 if mob else 120
    debut = e.y
    lb = 240
    xb = m if mob else (e.largeur - lb) // 2
    texte(e, "6 projets sur 24", xb, e.y, lb, 15, 400, DOUX, "left" if mob else "center")
    e.y += 32
    e.rect("Jauge projets", xb, e.y, lb, 2, "#333333")
    e.rect("Jauge projets remplie", xb, e.y, lb // 4, 2, ORANGE)
    e.y += 26
    bouton(e, "Afficher 6 projets de plus", m if mob else (e.largeur - 300) // 2, e.y, plein=False, l=L if mob else 300)
    e.y += 44
    note(e, "Charger plus — ajout de cartes", debut, [
        ("Déclencheur", "clic sur « Afficher 6 projets de plus »"),
        ("Effet", "la jauge s'allonge ; les 6 nouvelles cartes entrent comme celles de la grille ; le focus passe sur le titre de la "
                  "première nouvelle carte, annonce « 6 projets ajoutés » via une région aria-live"),
        ("Durée", "0,4 s la jauge, 0,6 s les cartes"), ("Courbe", COURBE),
        ("Décalage", "0,08 s entre cartes"),
        ("Mouvement réduit", "cartes et jauge mises à jour sans animation")])

    e.y += 96 if mob else 160
    appel(e)
    pied(e)


# ---------- Expériences (listing) ----------

CATEGORIES = [("Pilotage", "Monoplaces, GT et prototypes", "Prendre le volant d'une vraie voiture de course",
               "Briefing, tours encadrés par un pilote moniteur et restitution des données télémétriques en fin de session.",
               [("Stage GT initiation", "Circuit du Plateau", "249 €", "prototype"),
                ("Pilotage prototype", "Anneau des Crêtes", "890 €", "casque"),
                ("Coaching télémétrie", "Circuit du Plateau", "390 €", "cadrans"),
                ("Nuit d'endurance", "Anneau des Crêtes", "1 290 €", "nuit")]),
              ("Drift", "Glisse maîtrisée", "Apprendre à faire glisser l'arrière, en sécurité",
               "Piste arrosée, voitures à propulsion préparées par notre atelier, moniteurs champions de la discipline.",
               [("Drift initiation", "Piste de la Combe", "219 €", "drift"),
                ("Drift perfectionnement", "Piste de la Combe", "349 €", "fumee")]),
              ("Karting", "Entre amis ou en équipe", "Le karting comme les pilotes l'apprennent",
               "Karts 390 cm³ chronométrés, sessions sprint ou endurance, podium et classement envoyés le soir même.",
               [("Karting endurance 2 h", "Piste de la Combe", "89 €", "karting"),
                ("Grand prix entre amis", "Circuit du Plateau", "59 €", "etincelles")])]


def carte_experience(e, x, y, l, titre, lieu, prix, image, categorie):
    """Image 2:1 au coin bas droit coupé, badge, titre, lieu, bloc prix accolé au bouton. Renvoie le bas de la carte."""
    hi = l // 2
    e.image(f"Photo {titre}", x, y, l, hi, img(image))
    e.rect("Coin coupé", x + l - 24, y + hi - 24, 24, 24, NOIR)
    y += hi + 20
    y += e.instance("Badge/Neutre", x, y, nom=f"Badge {categorie}", libelle=categorie.upper())[1] + 12
    y += texte(e, titre, x, y, l, 22 if mobile(e) else 24, 700, BLANC, interligne=1.15) + 6
    y += texte(e, lieu, x, y, l, 15, 400, DOUX) + 20
    lp = 150
    e.rect(f"Prix {titre}", x, y, lp, 44, SURFACE, bordure=TRAIT)
    texte(e, "À partir de", x + 14, y + 4, lp - 28, 12, 400, DOUX)
    texte(e, prix, x + 14, y + 19, lp - 28, 17, 700, BLANC)
    bouton(e, "Voir l'offre", x + lp, y, l=l - lp)
    return y + 44


def bandeau_section(e, numero, titre, premier, dernier):
    """Numéro • titre, filet bas, flèches vers les sections voisines."""
    m, L = marge(e), contenu(e)
    texte(e, f"{numero}  •  {titre.upper()}", m, e.y + 12, L - 120, 18 if mobile(e) else 22, 700, BLANC)
    x = m + L - 44
    for sens, actif in (("chevron-down", not dernier), ("chevron-up", not premier)):
        if actif:
            e.instance("Bouton icône/Contour", x, e.y, nom=f"Section {'suivante' if sens == 'chevron-down' else 'précédente'}", nom_icone=sens)
            x -= 52
    e.y += 60
    e.rect(f"Filet {titre}", m, e.y, L, 1, TRAIT)
    e.y += 1


def experiences(e):
    m, L, mob = marge(e), contenu(e), mobile(e)
    e.y = entete(e)
    # Hero : grand titre, image sous calque orange, sommaire d'ancres
    debut = e.y
    e.y += 56 if mob else 96
    e.y += entete_section(e, "00", "Expériences de pilotage") + 24
    taille = 48 if mob else 104
    e.y += texte(e, "Prendre le volant\nsur circuit", m, e.y, L, taille, 700, BLANC, interligne=1.0) + (32 if mob else 56)
    hi = 240 if mob else 520
    li = e.largeur if mob else 720
    e.image("Visuel hero", 0, e.y, li, hi, img("vitesse"))
    e.rect("Calque orange", 0, e.y, li, hi, ORANGE, opacite=0.45)
    ancres = [(c[0], c[1]) for c in CATEGORIES] + [("Track days", "Votre voiture, notre circuit")]
    if mob:
        e.y += hi + 24
        xa, la = m, L
    else:
        xa, la = 720 + 80, e.largeur - 720 - 80 - m
    ya = e.y if mob else e.y + (hi - len(ancres) * 88) // 2
    for k, (nom, sous) in enumerate(ancres):
        e.rect(f"Filet ancre {nom}", xa, ya, la, 1, TRAIT)
        texte(e, f"0{k + 1}.", xa, ya + 20, 48, 15, 700, ORANGE)
        texte(e, nom, xa + 56, ya + 14, la - 100, 22 if mob else 26, 700, BLANC)
        texte(e, sous, xa + 56, ya + (46 if mob else 50), la - 100, 14, 400, DOUX)
        e.icone("chevron-right", xa + la - 24, ya + 30, 20, ORANGE)
        ya += 80 if mob else 88
    e.y = ya if mob else e.y + hi
    note(e, "Hero — titre révélé, image dévoilée, sommaire en cascade", debut, [
        ("Déclencheur", "chargement de la page (transition d'entrée de page)"),
        ("Effet", "titre révélé ligne par ligne (masque, translation 100 % → 0) ; image dévoilée de gauche à droite (clip-path 0 → 100 %) "
                  "pendant que le calque orange passe de 100 % à 45 % d'opacité ; ancres en fondu + translation de 32 px"),
        ("Durée", "0,8 s par ligne, 1 s l'image, 0,6 s par ancre"), ("Courbe", COURBE),
        ("Décalage", "0,12 s entre lignes ; image à +0,3 s ; ancres à +0,6 s puis 0,08 s entre elles"),
        ("Survol d'une ancre", "nom en orange, chevron décalé de 6 px vers la droite en 0,3 s"),
        ("Clic", "défilement fluide jusqu'à la section, focus déplacé sur son titre"),
        ("Mouvement réduit", "tout affiché d'emblée, saut direct à la section")])

    # Une section par catégorie
    for k, (nom, surtitre, titre, intro, offres) in enumerate(CATEGORIES):
        e.y += 72 if mob else 120
        debut = e.y
        bandeau_section(e, f"0{k + 1}", nom, k == 0, False)
        e.y += 32 if mob else 56
        if mob:
            e.y += texte(e, surtitre.upper(), m, e.y, L, 13, 700, ORANGE) + 8
            e.y += texte(e, titre, m, e.y, L, 30, 700, BLANC, interligne=1.1) + 12
            e.y += texte(e, intro, m, e.y, L, 16, 400, DOUX, interligne=1.55) + 32
            for j, (t, lieu, prix, image) in enumerate(offres):
                e.y = carte_experience(e, m, e.y, L, t, lieu, prix, image, nom) + (40 if j < len(offres) - 1 else 0)
        else:
            lg = 400
            yg = e.y + texte(e, surtitre.upper(), m, e.y, lg, 14, 700, ORANGE) + 12
            yg += texte(e, titre, m, yg, lg, 40, 700, BLANC, interligne=1.1) + 20
            yg += texte(e, intro, m, yg, lg - 40, 17, 400, DOUX, interligne=1.6)
            xg, lc = m + 500, (L - 500 - 32) // 2
            y = e.y
            for j in range(0, len(offres), 2):
                bas = [carte_experience(e, xg + c * (lc + 32), y, lc, *offres[j + c], nom) for c in range(min(2, len(offres) - j))]
                y = max(bas) + 56
            e.y = max(y - 56, yg)
        if k == 0:
            note(e, "Section — bandeau, texte et cartes en cascade", debut, [
                ("Déclencheur", "entrée du bandeau dans la fenêtre à 20 % (chaque section)"),
                ("Effet", "filet tracé de gauche à droite (0 → 100 %), numéro et titre en fondu ; colonne de gauche en fondu + "
                          "translation de 32 px ; cartes en fondu + translation de 64 px, image qui passe du noir et blanc à la couleur"),
                ("Durée", "0,6 s le filet et les textes, 0,6 s par carte, 1,2 s la couleur"), ("Courbe", COURBE),
                ("Décalage", "colonne à +0,2 s, cartes à +0,4 s puis 0,1 s entre elles"),
                ("Survol d'une carte", "image zoom 1,06 en 0,6 s (recadrée), bouton plein orange plus clair, prix qui s'éclaire"),
                ("Flèches", "défilement fluide vers la section précédente ou suivante"),
                ("Mouvement réduit", "contenu affiché directement, images en couleur d'emblée")])

    # Track days : grande carte en surimpression
    e.y += 72 if mob else 120
    debut = e.y
    bandeau_section(e, f"0{len(CATEGORIES) + 1}", "Track days", False, True)
    e.y += 32 if mob else 56
    hc = 420 if mob else 560
    e.image("Photo track days", m, e.y, L, hc, img("moteur"))
    e.rect("Voile track days", m, e.y, L, hc, NOIR, opacite=0.7)
    e.rect("Coin coupé track days", m + L - 32, e.y + hc - 32, 32, 32, NOIR)
    x, lt = m + (20 if mob else 56), L - (40 if mob else 112)
    y = e.y + hc - (56 if mob else 64) - 44
    ht = texte(e, "Roulez avec votre propre voiture sur nos circuits, sessions libres de 20 minutes.", 0, 0, lt if mob else 620,
               16 if mob else 18, 400, "#D4D4D4", interligne=1.5)
    e.elements.pop()
    h_titre = round((2 if mob else 1) * (32 if mob else 56) * 1.05)
    y -= ht + 24 + h_titre + 16
    texte(e, "TOUTE L'ANNÉE", x, y, lt, 13, 700, ORANGE)
    y += 28
    y += texte(e, "Track days ouverts à tous", x, y, lt, 32 if mob else 56, 700, BLANC, interligne=1.05) + 16
    y += texte(e, "Roulez avec votre propre voiture sur nos circuits, sessions libres de 20 minutes.", x, y, lt if mob else 620,
               16 if mob else 18, 400, "#D4D4D4", interligne=1.5) + 24
    bouton(e, "Voir les dates", x, y, l=lt if mob else 200)
    e.y += hc
    note(e, "Track days — carte plein cadre en parallaxe", debut, [
        ("Déclencheur", "défilement tant que la carte est visible"),
        ("Effet", "image en parallaxe (−40 → +40 px) dans son cadre, voile qui s'éclaircit de 85 % à 70 % ; titre révélé par masque "
                  "puis bouton en fondu"),
        ("Durée", "liée au défilement (parallaxe), 0,8 s le titre, 0,6 s le bouton"), ("Courbe", COURBE),
        ("Survol", "image zoom 1,04 en 0,6 s"),
        ("Mouvement réduit", "image fixe, titre et bouton affichés d'emblée")])

    e.y += 96 if mob else 160
    appel(e)
    pied(e)


# ---------- Annotations ----------

def annotations(desktop, nom):
    """Colonne d'annotations posée à droite du cadre desktop, à la même hauteur que chaque section."""
    a = Ecran(nom, 600, TOILE)
    a.rect("Hauteur de référence", 0, 0, 600, desktop.hauteur, TOILE)
    texte(a, "ANIMATIONS AU DÉFILEMENT", 96, 32, 460, 14, 700, "#555555")
    texte(a, "Notes reliées aux sections du cadre desktop à gauche. Mobile : mêmes effets, déclenchés carte par carte.",
            96, 56, 440, 14, 400, "#555555", interligne=1.4)
    bas = 120
    for k, n in enumerate(desktop.notes):
        debut, fin = n["debut"], max(n["fin"], n["debut"] + 40)
        a.rect(f"Accolade note {k + 1}", 0, debut, 3, fin - debut, NOTE_BORD)
        y = max(debut, bas)
        h_note = 20 + 22 + 12 + sum(texte(a, f"{c} : {v}", 0, 0, 400, 14, 400, "#222222", interligne=1.4) + 6 for c, v in n["items"]) + 14
        del a.elements[-len(n["items"]):]
        bloc = fond(a, f"Note {k + 1}", 96, y, 440, NOTE, rayon=4, bordure=NOTE_BORD)
        a.rect(f"Pastille note {k + 1}", 116, y + 20, 28, 22, "#222222", rayon=4)
        texte(a, f"A{k + 1}", 116, y + 23, 28, 13, 700, NOTE, "center")
        texte(a, n["titre"], 154, y + 20, 362, 16, 700, "#111111")
        yi = y + 20 + 22 + 12
        for c, v in n["items"]:
            yi += texte(a, f"{c} : {v}", 116, yi, 400, 14, 400, "#222222", interligne=1.4) + 6
        bloc["h"] = h_note
        ya = debut + 24
        a.rect(f"Trait note {k + 1}", 3, ya, 45, 1, NOTE_BORD)
        if y + 31 != ya:
            a.rect(f"Trait vertical note {k + 1}", 48, min(ya, y + 31), 1, abs(y + 31 - ya) + 1, NOTE_BORD)
        a.rect(f"Trait final note {k + 1}", 48, y + 31, 48, 1, NOTE_BORD)
        bas = y + h_note + 24
    return a


# ---------- Page « Animations » ----------

def panneau(a, x, y, l, h, etiquette):
    a.rect(f"Panneau {etiquette}", x, y, l, h, NOIR, rayon=6)
    texte(a, etiquette, x, y - 30, l, 14, 700, "#333333")


def effets(a):
    m = 80
    lp, hp, ecart = 400, 300, 40
    y = 64
    texte(a, "Effets clés : états avant, pendant, après", m, y, 1200, 44, 700, "#111111")
    y += 64
    texte(a, "Courbe commune " + COURBE + ", durée de référence 0,6 s. Avec prefers-reduced-motion : reduce, l'état « après » "
            "est affiché directement, sans mouvement.", m, y, 1100, 18, 400, "#444444", interligne=1.5)
    y += 96
    blocs = [("1. Révélation de masque — titres éditoriaux", "Chaque ligne glisse de 100 % à 0 sous un cadre qui masque le débordement, "
              "puis le trait orange se trace. Utilisé : hero, manifeste, intro de listing, appel final."),
             ("2. Fondu + translation de 32 px en cascade — cartes", "Opacité 0 → 1 et translation 32 px → 0, 0,12 s entre cartes. "
              "Utilisé : pôles, actualités, partenaires, grille de projets."),
             ("3. Compteur qui défile — chiffres clés", "Valeur de 0 à la cible en 1,6 s, décélération forte, 0,15 s entre chiffres. "
              "Valeur finale présente dans le DOM.")]
    temps = ["AVANT · t = 0 s", "PENDANT · t = 0,3 s", "APRÈS · t = 0,6 s"]
    for b, (titre, desc) in enumerate(blocs):
        texte(a, titre, m, y, 1200, 26, 700, "#111111")
        y += texte(a, desc, m, y + 40, 1200, 16, 400, "#444444", interligne=1.5) + 40 + 56
        for k in range(3):
            x = m + k * (lp + ecart)
            t = temps[k] if b < 2 else temps[k].replace("0,3 s", "0,8 s").replace("0,6 s", "1,6 s")
            panneau(a, x, y, lp, hp, t)
            if b == 0:
                xi, yi = x + 32, y + 72
                lignes = ["L'endurance", "se construit"]
                for j, li in enumerate(lignes):
                    a.rect(f"Cadre masque {j + 1}", xi, yi + j * 56, 336, 56, NOIR, bordure="#3A3A3A" if k == 0 else None)
                    decal = [56, 0, 0][k] if j == 0 else [56, 30, 0][k]
                    if decal < 56:
                        texte(a, li, xi, yi + j * 56 + decal, 336, 52, 700, BLANC, interligne=1.0)
                        a.rect(f"Masque bas {j + 1}", xi - 4, yi + (j + 1) * 56, 344, 60, NOIR)
                if k == 2:
                    a.rect("Trait tracé", xi, yi + 116, 300, 6, ORANGE)
                elif k == 1:
                    a.rect("Trait en cours", xi, yi + 116, 0 + 60, 6, ORANGE, opacite=0.6)
                texte(a, ["Masques vides : le texte est sous le cadre", "Ligne 1 en place, ligne 2 à mi-course",
                         "Lignes en place, trait tracé"][k], x + 32, y + hp - 48, lp - 64, 14, 400, DOUX)
            elif b == 1:
                lc = 104
                for j in range(3):
                    xc = x + 32 + j * (lc + 12)
                    decal = [[32, 32, 32], [0, 16, 32], [0, 0, 0]][k][j]
                    op = [[0, 0, 0], [1, 0.5, 0], [1, 1, 1]][k][j]
                    yc = y + 64 + decal
                    if op == 0:
                        a.rect(f"Carte invisible {j + 1}", xc, yc, lc, 150, NOIR, bordure="#3A3A3A")
                        continue
                    a.image(f"Carte {j + 1}", xc, yc, lc, 96, img(["karting", "prototype", "drift"][j]))
                    a.rect(f"Titre carte {j + 1}", xc, yc + 108, lc - 20, 10, BLANC)
                    a.rect(f"Texte carte {j + 1}", xc, yc + 128, lc - 40, 8, "#555555")
                    if op < 1:
                        a.rect(f"Voile opacité {j + 1}", xc, yc, lc, 150, NOIR, opacite=1 - op)
                texte(a, ["Cartes à opacité 0, décalées de 32 px", "1 en place, 2 à mi-course, 3 pas encore partie",
                         "Les trois cartes en place"][k], x + 32, y + hp - 48, lp - 64, 14, 400, DOUX)
            else:
                vals = [("0", "0"), ("98", "8 400"), ("140", "12 000")][k]
                for j, v in enumerate(vals):
                    xc = x + 32 + j * 176
                    a.rect(f"Filet compteur {j + 1}", xc, y + 56, 160, 1, "#3A3A3A")
                    a.rect(f"Repère compteur {j + 1}", xc, y + 56, [0, 22, 32][k], 3, ORANGE)
                    texte(a, v, xc, y + 80, 170, 56, 700, BLANC, interligne=1.0)
                    texte(a, ["ingénieurs", "pilotes par an"][j], xc, y + 148, 160, 14, 400, DOUX)
                texte(a, ["Compteurs à 0, repères repliés", "Valeurs à environ 70 %, déjà ralenties",
                         "Valeurs finales, repères à 32 px"][k], x + 32, y + hp - 48, lp - 64, 14, 400, DOUX)
        # Frise temporelle
        yf = y + hp + 32
        a.rect("Frise", m, yf, 3 * lp + 2 * ecart, 2, "#C4C4C4")
        for k in range(3):
            xk = m + k * (lp + ecart) + lp // 2
            a.rect(f"Jalon {k + 1}", xk - 6, yf - 5, 12, 12, ORANGE if k else "#888888", rayon=6)
        texte(a, "Mouvement réduit : l'état « après » est rendu immédiatement, sans transition.", m, yf + 24, 1200, 15, 400, "#555555")
        y = yf + 24 + 20 + 96
    a.y = y


def pages():
    def ecrans(f, nom_notes):
        d, t, mo = Ecran("Desktop", 1440, NOIR), Ecran("Tablette", 768, NOIR), Ecran("Mobile", 390, NOIR)
        for e in (d, t, mo):
            e.notes = []
            f(e)
        return [d, annotations(d, nom_notes), t, mo]
    a = Ecran("Effets clés", 1440, "#F4F4F2")
    effets(a)
    a.rect("Marge basse", 0, a.y, 10, 1, "#F4F4F2")
    return [("Accueil", ecrans(accueil, "Annotations accueil")), ("Projets", ecrans(listing, "Annotations projets")),
            ("Expériences", ecrans(experiences, "Annotations expériences")), ("Animations", [a])]
