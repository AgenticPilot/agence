"""Blocs de page communs aux maquettes. Chaque bloc pose ses éléments à partir de e.y et avance e.y."""
import os

from maquette import ICI, police

GRIS = {"fond": "#F4F5F7", "trait": "#DADDE3", "doux": "#5B6170", "texte": "#16181D", "surface": "#FFFFFF"}


def c(e):
    """Couleurs de texte, de trait et de surface de l'écran : GRIS (fond clair) sauf palette posée par le site (e.couleurs)."""
    return getattr(e, "couleurs", GRIS)


def img(site, nom):
    return os.path.join(ICI, "images", site, f"{nom}.jpg")


def marge(e):
    return 120 if e.largeur >= 1024 else 24 if tablette(e) else 16


def contenu(e):
    return e.largeur - 2 * marge(e)


def mobile(e):
    return e.largeur < 1024


def tablette(e):
    """768 : mise en page mobile (menu burger, filtres en panneau) avec des grilles sur deux colonnes."""
    return 640 <= e.largeur < 1024


def colonnes(e, desktop, mobile_=1, tablette_=None):
    """Colonnes d'une grille selon la largeur ; en tablette deux au plus par défaut (grille auto-fill des fronts, cartes de 240 px au moins)."""
    if not mobile(e):
        return desktop
    if tablette(e):
        return tablette_ or max(mobile_, min(desktop, 2))
    return mobile_


def bouton(e, txt, x, y, fond, couleur="#FFFFFF", l=None, contour=False, petit=False, icone=None):
    """Copie du composant Bouton (Primaire ou Contour) ; une couleur égale à un token de la charte reste liée au token."""
    variante = "Contour" if contour else "Primaire"
    params = {"libelle": txt, "fond_impose": fond, "texte_impose": None if contour else couleur, "petit": petit}
    if l:
        params["l"] = l
    if icone:
        params["icone_avant"] = icone
        variante += " avec icône"
    return e.instance(f"Bouton/{variante}{' petit' if petit else ''}", x, y, nom=f"Bouton {txt}", **params)[0]


def champ(e, libelle, x, y, l, valeur="", liste=False):
    """Copie du composant Champ (texte ou liste déroulante). Renvoie la hauteur."""
    return e.instance("Champ/Liste déroulante" if liste else "Champ/Texte", x, y, nom=f"Champ {libelle}", libelle=libelle, valeur=valeur,
                      l=l, liste=liste)[1]


ICONES_ACTIONS = {"compte": "user", "panier": "shopping-cart", "rechercher": "search", "favoris": "heart"}


def icone_action(libelle):
    """Icône d'une action d'en-tête d'après son libellé (« Panier (3) » → shopping-cart), user par défaut."""
    return next((i for mot, i in ICONES_ACTIONS.items() if mot in libelle.lower()), "user")


def entete(e, T, liens, actions=("Compte", "Panier")):
    m = marge(e)
    if T.get("bandeau"):
        e.rect("Bandeau info", 0, e.y, e.largeur, 36, T["primaire"])
        court = mobile(e) and not tablette(e)
        e.texte(T["bandeau"].split(" · ")[0] if court else T["bandeau"], m, e.y + 9, contenu(e), 14, 400, "#FFFFFF", "center" if court else "left")
        e.y += 36
    h = 64 if mobile(e) else 80
    e.rect("En-tête", 0, e.y, e.largeur, h, "#FFFFFF", bordure=GRIS["trait"])
    e.texte(T["nom"], m, e.y + (16 if mobile(e) else 22), 260, 26 if mobile(e) else 30, 800, T["logo"])
    if mobile(e):
        for i, (a, icone) in enumerate((("Menu", "menu"), ("Accessibilité renforcée", "person-standing"))):
            e.instance("Bouton icône/Fantôme", e.largeur - m - 44 - i * 52, e.y + 10, nom=f"Bouton {a}", nom_icone=icone)
    else:
        x = m + 260
        for lien in liens:
            e.texte(lien, x, e.y + 29, 200, 16, 600, GRIS["texte"])
            x += round(police(600, 16).getlength(lien)) + 36
        x = e.largeur - m
        for a in reversed(actions):
            x -= round(police(400, 15).getlength(a)) + 28 + 32
            e.icone(icone_action(a), x, e.y + 30, 20, GRIS["texte"])
            e.texte(a, x + 28, e.y + 29, 160, 15, 400, GRIS["texte"])
    e.y += h


def fil(e, *items):
    """Copie du composant Fil d'Ariane (en mobile sous 640, seulement les deux derniers niveaux)."""
    e.y += 8
    e.y += e.instance("Fil d'Ariane/Fil d'Ariane", marge(e), e.y, etapes=items[-2:] if mobile(e) and not tablette(e) else items)[1] + 8


def hero(e, T, image, titre, sous, cta, cta2=None, h=None, reserve=0):
    """Texte et boutons centrés verticalement dans la hauteur du visuel, moins `reserve` (bloc qui chevauche le bas)."""
    h = h or (520 if tablette(e) else 460 if mobile(e) else 560)
    m = marge(e)
    e.image("Visuel hero", 0, e.y, e.largeur, h, image)
    e.rect("Voile hero", 0, e.y, e.largeur, h, T.get("voile", "#000000"), opacite=0.5)
    debut = len(e.elements)
    l = 640 if tablette(e) or not mobile(e) else contenu(e)
    y = e.y
    y += e.texte(titre, m, y, l, 44 if tablette(e) else 34 if mobile(e) else 52, 800, "#FFFFFF", interligne=1.1) + 16
    y += e.texte(sous, m, y, l, 17 if mobile(e) else 20, 400, "#FFFFFF") + 32
    x = m + bouton(e, cta, m, y, T["accent"], T.get("sur_accent", "#111111")) + 12
    if cta2 and (tablette(e) or not mobile(e)):
        bouton(e, cta2, x, y, "#FFFFFF", T["primaire"])
    decalage = (h - reserve - (y + 44 - e.y)) // 2
    for el in e.elements[debut:]:
        el["y"] += decalage
    e.y += h


def titre_section(e, titre, lien=None, y_marge=56):
    e.y += y_marge
    avec_lien = lien and (tablette(e) or not mobile(e))
    e.texte(titre, marge(e), e.y, contenu(e) - (200 if avec_lien else 0), 24 if mobile(e) else 32, 800, c(e)["texte"])
    if avec_lien:
        e.texte(lien + "  →", e.largeur - marge(e) - 240, e.y + 10, 240, 16, 700, c(e)["texte"], "right")
    e.y += 56 if mobile(e) else 64


def largeurs_une(e, ecart=24):
    """Largeurs de la carte à la une et des deux cartes empilées : 8 et 4 colonnes sur 12 en desktop, 6 et 6 en tablette."""
    if tablette(e):
        l = (contenu(e) - ecart) // 2
        return l, l
    col = (contenu(e) - 11 * ecart) / 12
    return round(8 * col + 7 * ecart), round(4 * col + 3 * ecart)


def grille(e, n, colonnes_desktop, carte, h, colonnes_mobile=1, ecart=24, defilement=False, colonnes_tablette=None, une=None):
    """Pose n cartes en grille. defilement=True en mobile : une rangée qui déborde (carrousel, deux diapositives en tablette).
    une : hauteur du visuel des cartes d'articles ; hors mobile, la première à gauche, visuel allongé (carte(..., h_img=…)) pour égaler
    les deux suivantes empilées à droite (grille d'articles des fronts : 8/4 en desktop, 6/6 en tablette), les autres en grille dessous."""
    m = marge(e)
    if mobile(e) and defilement:
        l = (contenu(e) - 12) // 2 if tablette(e) else round(contenu(e) * 0.8)
        for i in range(n):
            carte(e, m + i * (l + 12), e.y, l, i)
        e.y += h
        return
    if une and (tablette(e) or not mobile(e)):
        l, ld = largeurs_une(e, ecart)
        carte(e, m, e.y, l, 0, h_img=une + h + ecart)
        for i in (1, 2):
            carte(e, m + l + ecart, e.y + (i - 1) * (h + ecart), ld, i)
        e.y += 2 * h + ecart
        if n > 3:
            e.y += ecart
            grille(e, n - 3, colonnes_desktop, lambda e, x, y, l, i: carte(e, x, y, l, i + 3), h, colonnes_mobile, ecart,
                   colonnes_tablette=colonnes_tablette)
        return
    impair_de_trois = n % 2 and n % 3 == 0 and colonnes_desktop >= 3
    cols = colonnes(e, colonnes_desktop, colonnes_mobile, colonnes_tablette or (3 if impair_de_trois else None))
    l = (contenu(e) - (cols - 1) * ecart) // cols
    for i in range(n):
        carte(e, m + (i % cols) * (l + ecart), e.y + (i // cols) * (h + ecart), l, i)
    e.y += ((n + cols - 1) // cols) * (h + ecart) - ecart


def points_carrousel(e, n, couleur):
    x = e.largeur // 2 - n * 10
    e.y += 20
    for i in range(n):
        e.rect(f"Point {i + 1}", x + i * 20, e.y, 10, 10, couleur if i == 0 else c(e)["trait"], rayon=5)
    e.y += 10


def pagination(e, couleur=None, pages=4):
    """Copies des composants Pagination ; la couleur vient de la charte (color.primary)."""
    e.y += 40
    x = e.largeur // 2 - (pages + 2) * 24
    e.instance("Pagination/Précédent", x, e.y, nom="Page précédente")
    for k in range(1, pages + 1):
        e.instance("Pagination/Page courante" if k == 1 else "Pagination/Page", x + k * 48, e.y, nom=f"Page {k}", numero=str(k))
    e.instance("Pagination/Suivant", x + (pages + 1) * 48, e.y, nom="Page suivante")
    e.y += 44


def facettes(e, x, y, l, groupes, couleur, coches=()):
    """groupes : [(titre, [options])], coches : options cochées. Renvoie la hauteur occupée."""
    y0 = y
    e.texte("Filtrer", x, y, l, 20, 800, c(e)["texte"])
    y += 44
    for titre, options in groupes:
        e.rect(f"Séparateur {titre}", x, y, l, 1, c(e)["trait"])
        y += 16
        e.texte(titre, x, y, l, 16, 700, c(e)["texte"])
        y += 32
        y -= 6
        for o in options:
            e.instance("Case à cocher/Cochée" if o in coches else "Case à cocher/Non cochée", x, y, nom=f"Case {o}", libelle=o)
            y += 36
        y += 6
        y += 12
    return y - y0


def barre_tri(e, x, y, l, total, couleur=None):
    """Total, liste déroulante de tri (copie du composant Champ) et bascule grille / liste (copies de Bouton icône)."""
    _, h = e.instance("Champ/Liste déroulante", x + l - 240, y, nom="Tri", libelle="Trier par", valeur="Pertinence", l=240, liste=True)
    e.texte(total, x, y + h - 32, 400, 16, 600, c(e)["texte"])
    if tablette(e) or not mobile(e):
        e.instance("Bouton icône/Primaire", x + l - 352, y + h - 44, nom="Vue grille", nom_icone="layout-grid")
        e.instance("Bouton icône/Contour", x + l - 300, y + h - 44, nom="Vue liste", nom_icone="rows-3")
    return h + 24


def puces_filtres(e, x, y, filtres, couleur):
    for f in filtres:
        l = len(f) * 8 + 44
        e.rect(f"Filtre {f}", x, y, l, 36, c(e)["surface"], rayon=18, bordure=couleur)
        e.texte(f + "  ×", x, y + 8, l, 14, 600, couleur, "center")
        x += l + 8
    return 52


def newsletter(e, T, titre, texte):
    e.y += 72
    m = marge(e)
    l = contenu(e) if mobile(e) else 560
    hauteur_textes = 40 + e.texte(titre, m, e.y + 40, l, 28, 800, "#FFFFFF") + 12
    hauteur_textes += e.texte(texte, m, e.y + hauteur_textes, l, 17, 400, "#FFFFFF")
    h = hauteur_textes + (108 if tablette(e) else 160) if mobile(e) else 200
    e.elements.insert(len(e.elements) - 2, {"t": "rect", "nom": "Newsletter", "x": 0, "y": e.y, "l": e.largeur, "h": h, "c": T["primaire"],
                                            "r": 0, "b": None, "o": 1})
    if tablette(e):
        y = e.y + hauteur_textes + 24
        e.instance("Champ/Texte sans libellé", m, y, nom="Champ e-mail", libelle="Votre adresse e-mail", l=contenu(e) - 156)
        bouton(e, "S'inscrire", e.largeur - m - 144, y, T["accent"], T.get("sur_accent", "#111111"), 144)
    elif mobile(e):
        y = e.y + hauteur_textes + 24
        e.instance("Champ/Texte sans libellé", m, y, nom="Champ e-mail", libelle="Votre adresse e-mail", l=contenu(e))
        bouton(e, "S'inscrire", m, y + 56, T["accent"], T.get("sur_accent", "#111111"), contenu(e))
    else:
        e.instance("Champ/Texte sans libellé", e.largeur - m - 520, e.y + 78, nom="Champ e-mail", libelle="Votre adresse e-mail", l=360)
        bouton(e, "S'inscrire", e.largeur - m - 144, e.y + 78, T["accent"], T.get("sur_accent", "#111111"), 144)
    e.y += h
    e.fin_newsletter = e.y


def pied(e, T, colonnes):
    e.y += 0 if getattr(e, "fin_newsletter", None) == e.y else 80
    m = marge(e)
    liens_max = max(len(liens) for _, liens in colonnes)
    h = 146 + 30 * liens_max + 110 if tablette(e) else 110 + 60 * len(colonnes) + 110 if mobile(e) else 88 + 30 * liens_max + 110
    e.rect("Pied de page", 0, e.y, e.largeur, h, T.get("pied", "#111318"))
    e.texte(T["nom"], m, e.y + 48, 300, 28, 800, "#FFFFFF")
    if tablette(e):
        l = contenu(e) // len(colonnes)
        for k, (titre, liens) in enumerate(colonnes):
            e.texte(titre, m + k * l, e.y + 110, l - 24, 16, 700, "#FFFFFF")
            e.texte("\n".join(liens), m + k * l, e.y + 146, l - 24, 15, 400, "#B8BCC6", interligne=2)
    elif mobile(e):
        y = e.y + 110
        for titre, _ in colonnes:
            e.texte(titre + "   +", m, y, contenu(e), 17, 700, "#FFFFFF")
            e.rect(f"Séparateur {titre}", m, y + 40, contenu(e), 1, "#3A3E47")
            y += 60
    else:
        x = m + 340
        l = (contenu(e) - 340) // len(colonnes)
        for titre, liens in colonnes:
            e.texte(titre, x, e.y + 52, l, 16, 700, "#FFFFFF")
            e.texte("\n".join(liens), x, e.y + 88, l, 15, 400, "#B8BCC6", interligne=2)
            x += l
    e.rect("Ligne légale", m, e.y + h - 72, contenu(e), 1, "#3A3E47")
    e.texte("Mentions légales · Données personnelles · Accessibilité : partiellement conforme · Plan du site", m, e.y + h - 52,
            contenu(e), 14, 400, "#B8BCC6")
    e.y += h
