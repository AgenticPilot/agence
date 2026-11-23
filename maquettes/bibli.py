"""Composants de boilerplates-ui dessinés pour Penpot.

Chaque composant est une fonction qui renvoie un arbre de nœuds (N) dont les couleurs et rayons sont des noms de tokens.
Le même arbre sert au composant principal (bibliothèque) et à ses copies (maquettes) : une copie garde la structure et les
noms, ses formes pointent vers celles du principal (shapeRef) et Penpot sait qu'elle en dérive.
Dimensions et styles tirés de packages/css/components/*.css (taille tactile 44, rayon md 8, etc.)."""
import uuid

import chartes
import icones
from maquette import geo, nb_lignes, police

ESPACE = uuid.UUID("6b1e0c1e-8d0f-4a51-9e5e-2f0b1f3a0001")
POLICE = "sourcesanspro"


class N:
    def __init__(self, type_, nom, x, y, l, h, fond=None, trait=None, epaisseur=1, rayon=None, enfants=(), segments=None,
                 align="left", icone=None, interligne=1.2, opacite=1):
        self.type, self.nom, self.x, self.y, self.l, self.h = type_, nom, x, y, l, h
        self.fond, self.trait, self.epaisseur, self.rayon = fond, trait, epaisseur, rayon
        self.enfants, self.segments, self.align, self.icone = list(enfants), segments, align, icone
        self.interligne, self.opacite = interligne, opacite


def seg(texte, taille=16, graisse=400, couleur="color.text", souligne=False):
    return {"texte": texte, "taille": taille, "graisse": graisse, "couleur": couleur, "souligne": souligne}


def largeur(segments):
    return sum(police(s["graisse"], s["taille"]).getlength(s["texte"]) for s in segments)


def texte(nom, x, y, segments, l=None, align="left", interligne=1.2):
    """Texte sur une ligne (l=None : largeur du contenu) ou en paragraphe de largeur l."""
    if l is None:
        l = round(largeur(segments) * 1.04) + 2  # marge : Penpot coupe un peu plus tôt que Pillow (marge de 1 px, espaces de fin)
        h = round(max(s["taille"] for s in segments) * interligne)
    else:
        s = segments[0]
        h = round(nb_lignes("".join(x["texte"] for x in segments), l, s["taille"], s["graisse"], interligne) * s["taille"] * interligne)
    return N("texte", nom, x, y, l, h, segments=segments, align=align, interligne=interligne)


def icone(nom, x, y, taille=20, couleur="color.text"):
    return N("icone", "Icône", x, y, taille, taille, trait=couleur, icone=nom)


# ---------- Composants ----------

BOUTONS = {"Primaire": ("color.primary", "color.primary", "color.on-primary"),
           "Contour": ("color.surface", "color.primary", "color.primary"),
           "Secondaire": ("color.primary-surface", "color.primary-surface", "color.primary-dark"),
           "Fantôme": (None, None, "color.text")}


def bouton(variante="Primaire", libelle="Bouton", petit=False, l=None, icone_avant=None, fond_impose=None, texte_impose=None):
    """fond_impose / texte_impose : couleurs hors charte (ex. accent d'un site), posées en surcharge de la copie."""
    fond, bord, couleur = BOUTONS[variante]
    if fond_impose:
        fond, bord = ("color.surface", fond_impose) if variante == "Contour" else (fond_impose, fond_impose)
    if texte_impose:
        couleur = texte_impose
    h, pad, taille = (36, 12, 14) if petit else (44, 16, 16)
    t = texte("Libellé", 0, 0, [seg(libelle, taille, 500, couleur)])
    largeur_icone = 28 if icone_avant else 0
    l = l or round(t.l) + 2 * pad + largeur_icone
    t.x, t.y = (l - t.l + largeur_icone) / 2, (h - t.h) / 2
    enfants = [t] + ([icone(icone_avant, t.x - 28, (h - 20) / 2, 20, couleur)] if icone_avant else [])
    return N("cadre", "Bouton", 0, 0, l, h, fond=fond, trait=bord, rayon="radius.md", enfants=enfants)


def bouton_icone(variante="Contour", nom_icone="menu", petit=False):
    fond, bord, couleur = BOUTONS[variante]
    c = 36 if petit else 44
    return N("cadre", "Bouton icône", 0, 0, c, c, fond=fond, trait=bord, rayon="radius.md", enfants=[icone(nom_icone, (c - 20) / 2, (c - 20) / 2, 20, couleur)])


def lien(libelle="Lien", taille=16):
    t = texte("Libellé", 0, 0, [seg(libelle, taille, 400, "color.primary", souligne=True)])
    return N("cadre", "Lien", 0, 0, t.l, t.h, enfants=[t])


def champ(libelle="Libellé", valeur="", aide=None, erreur=None, l=320, multiligne=False, liste=False, requis=False, sans_libelle=False):
    """sans_libelle : libellé masqué visuellement (nom accessible par aria-label ou libellé réservé aux lecteurs d'écran),
    `valeur` vide affiche alors `libelle` comme texte indicatif."""
    if sans_libelle:
        enfants, y = [], 0
        if not valeur:
            valeur, indicatif = libelle, True
        else:
            indicatif = False
    else:
        enfants = [texte("Libellé", 0, 0, [seg(libelle, 16, 500)] + ([seg(" (obligatoire)", 16, 400, "color.text-muted")] if requis else []))]
        y = enfants[0].h + 4
        indicatif = not valeur
    if aide:
        a = texte("Aide", 0, y, [seg(aide, 14, 400, "color.text-muted")], l=l)
        enfants.append(a)
        y += a.h + 4
    h_saisie = 88 if multiligne else 44
    saisie = N("cadre", "Saisie", 0, y, l, h_saisie, fond="color.surface", trait="color.error" if erreur else "color.border",
               epaisseur=2 if erreur else 1, rayon="radius.md",
               enfants=[texte("Valeur", 12, 11 if multiligne else 14, [seg(valeur or " ", 16, 400, "color.text-muted" if indicatif else "color.text")], l=l - 24 - (32 if liste else 0))])
    if liste:
        saisie.enfants.append(icone("chevron-down", l - 32, (h_saisie - 20) / 2))
    enfants.append(saisie)
    y += h_saisie
    if erreur:
        y += 4
        enfants += [icone("circle-alert", 0, y + 1, 16, "color.error"), texte("Erreur", 22, y, [seg(erreur, 14, 400, "color.error")])]
        y += enfants[-1].h
    return N("cadre", "Champ", 0, 0, l, y, enfants=enfants)


def case(libelle="Option", cochee=False, rond=False):
    marque = N("cadre", "Case", 0, 12, 20, 20, fond="color.primary" if cochee else "color.surface", trait="color.primary" if cochee else "color.border",
               rayon="radius.full" if rond else 4)
    if cochee and rond:
        marque.fond, marque.enfants = "color.surface", [N("rect", "Point", 5, 5, 10, 10, fond="color.primary", rayon="radius.full")]
    elif cochee:
        marque.enfants = [icone("check", 2, 2, 16, "color.on-primary")]
    t = texte("Libellé", 28, 0, [seg(libelle)])
    t.y = (44 - t.h) / 2
    return N("cadre", "Radio" if rond else "Case à cocher", 0, 0, 28 + t.l, 44, enfants=[marque, t])


def interrupteur(libelle="Option", actif=False):
    piste = N("cadre", "Piste", 0, 10, 44, 24, fond="color.primary" if actif else "color.border", trait="color.primary" if actif else "color.border",
              rayon="radius.full", enfants=[N("rect", "Curseur", 21 if actif else 1, 1, 20, 20, fond="color.surface", rayon="radius.full")])
    t = texte("Libellé", 56, 0, [seg(libelle)])
    t.y = (44 - t.h) / 2
    return N("cadre", "Interrupteur", 0, 0, 56 + t.l, 44, enfants=[piste, t])


TONS = {"Neutre": ("color.surface-muted", "color.text"), "Info": ("color.info-surface", "color.info"),
        "Succès": ("color.success-surface", "color.success"), "Avertissement": ("color.warning-surface", "color.warning"),
        "Erreur": ("color.error-surface", "color.error")}


def badge(ton="Neutre", libelle="Badge"):
    fond, couleur = TONS[ton]
    t = texte("Libellé", 8, 1, [seg(libelle, 14, 600, couleur)], interligne=1.5)
    return N("cadre", "Badge", 0, 0, t.l + 16, t.h + 2, fond=fond, trait=couleur, rayon="radius.full", enfants=[t])


ICONES_ALERTE = {"Info": "info", "Succès": "circle-check", "Avertissement": "triangle-alert", "Erreur": "circle-alert"}


def alerte(ton="Info", titre="Titre de l'alerte", message="Message de l'alerte.", l=560):
    fond, couleur = TONS[ton]
    t1 = texte("Titre", 52, 12, [seg(titre, 16, 600, couleur)], l=l - 68)
    t2 = texte("Message", 52, 12 + t1.h + 4, [seg(message, 16, 400, couleur)], l=l - 68, interligne=1.5)
    h = t2.y + t2.h + 12
    return N("cadre", "Alerte", 0, 0, l, h, fond=fond, rayon="radius.md",
             enfants=[N("rect", "Filet", 0, 0, 4, h, fond=couleur), icone(ICONES_ALERTE[ton], 20, 14, 20, couleur), t1, t2])


def carte(titre="Titre de la carte", texte_carte="Texte de la carte, sur deux lignes au plus.", action="Action", l=360, image=None):
    h_media = round(l * 9 / 16)
    t1 = texte("Titre", 24, h_media + 24, [seg(titre, 20, 600)], l=l - 48)
    t2 = texte("Texte", 24, t1.y + t1.h + 8, [seg(texte_carte, 16, 400, "color.text-muted")], l=l - 48, interligne=1.5)
    b = bouton("Primaire", action)
    b.nom, b.x, b.y = "Action", 24, t2.y + t2.h + 24
    media = N("rect", "Média", 0, 0, l, h_media, fond="color.surface-muted")
    media.image = image
    return N("cadre", "Carte", 0, 0, l, b.y + 44 + 24, fond="color.surface", trait="color.border-subtle", rayon="radius.md",
             enfants=[media, t1, t2, b])


def fil_ariane(etapes=("Accueil", "Rubrique", "Page courante")):
    s = []
    for i, e in enumerate(etapes):
        if i:
            s.append(seg("  ›  ", 14, 400, "color.text-muted"))
        dernier = i == len(etapes) - 1
        s.append(seg(e, 14, 600 if dernier else 400, "color.text" if dernier else "color.primary", souligne=not dernier))
    t = texte("Étapes", 0, 0, s)
    t.y = (44 - t.h) / 2
    return N("cadre", "Fil d'Ariane", 0, 0, t.l, 44, enfants=[t])


def page(numero="2", courante=False):
    t = texte("Numéro", 0, 0, [seg(numero, 16, 600 if courante else 400, "color.on-primary" if courante else "color.primary", souligne=not courante)])
    l = max(44, round(t.l) + 24)
    t.x, t.y = (l - t.l) / 2, (44 - t.h) / 2
    return N("cadre", "Page", 0, 0, l, 44, fond="color.primary" if courante else None, rayon="radius.md", enfants=[t])


def page_fleche(sens="suivant"):
    nom = "chevron-right" if sens == "suivant" else "chevron-left"
    return N("cadre", "Page", 0, 0, 44, 44, rayon="radius.md", enfants=[icone(nom, 12, 12, 20, "color.primary")])


def onglet(libelle="Onglet", actif=False):
    t = texte("Libellé", 16, 0, [seg(libelle, 16, 500, "color.primary" if actif else "color.text-muted")])
    t.y = (44 - t.h) / 2
    l = t.l + 32
    return N("cadre", "Onglet", 0, 0, l, 44, enfants=[t, N("rect", "Indicateur", 0, 41, l, 3, fond="color.primary" if actif else None)])


def avatar(initiales="KM", taille=44):
    t = texte("Initiales", 0, 0, [seg(initiales, 20 if taille >= 64 else 14, 600, "color.on-primary")])
    t.x, t.y = (taille - t.l) / 2, (taille - t.h) / 2
    return N("cadre", "Avatar", 0, 0, taille, taille, fond="color.primary", rayon="radius.full", enfants=[t])


def separateur(l=320):
    return N("cadre", "Séparateur", 0, 0, l, 1, fond="color.border-subtle")


def icone_seule(nom_icone="menu", taille=24, couleur="color.text"):
    return N("cadre", "Icône", 0, 0, taille, taille, enfants=[icone(nom_icone, 0, 0, taille, couleur)])


# Catalogue : nom Penpot (chemin/nom) → (fonction, paramètres du principal)
CATALOGUE = {}
for v in BOUTONS:
    CATALOGUE[f"Bouton/{v}"] = (bouton, {"variante": v})
    CATALOGUE[f"Bouton/{v} petit"] = (bouton, {"variante": v, "petit": True})
    CATALOGUE[f"Bouton/{v} avec icône"] = (bouton, {"variante": v, "icone_avant": "arrow-right"})
for v in ("Contour", "Fantôme", "Primaire"):
    CATALOGUE[f"Bouton icône/{v}"] = (bouton_icone, {"variante": v})
CATALOGUE.update({
    "Lien/Lien": (lien, {}),
    "Champ/Texte": (champ, {"valeur": "Valeur saisie"}),
    "Champ/Texte avec aide": (champ, {"aide": "Texte d'aide sous le libellé."}),
    "Champ/Texte en erreur": (champ, {"valeur": "Valeur invalide", "erreur": "Message d'erreur explicite."}),
    "Champ/Liste déroulante": (champ, {"valeur": "Option choisie", "liste": True}),
    "Champ/Texte sans libellé": (champ, {"libelle": "Texte indicatif", "sans_libelle": True}),
    "Champ/Liste déroulante sans libellé": (champ, {"valeur": "Option choisie", "liste": True, "sans_libelle": True}),
    "Champ/Zone de texte": (champ, {"multiligne": True}),
    "Case à cocher/Cochée": (case, {"cochee": True}),
    "Case à cocher/Non cochée": (case, {}),
    "Radio/Sélectionné": (case, {"cochee": True, "rond": True}),
    "Radio/Non sélectionné": (case, {"rond": True}),
    "Interrupteur/Activé": (interrupteur, {"actif": True}),
    "Interrupteur/Désactivé": (interrupteur, {}),
    **{f"Badge/{t}": (badge, {"ton": t}) for t in TONS},
    **{f"Alerte/{t}": (alerte, {"ton": t}) for t in ICONES_ALERTE},
    "Carte/Carte": (carte, {}),
    "Fil d'Ariane/Fil d'Ariane": (fil_ariane, {}),
    "Pagination/Page": (page, {}),
    "Pagination/Page courante": (page, {"numero": "1", "courante": True}),
    "Pagination/Précédent": (page_fleche, {"sens": "precedent"}),
    "Pagination/Suivant": (page_fleche, {}),
    "Onglet/Actif": (onglet, {"actif": True}),
    "Onglet/Inactif": (onglet, {}),
    "Avatar/Moyen": (avatar, {}),
    "Avatar/Grand": (avatar, {"taille": 64}),
    "Séparateur/Horizontal": (separateur, {}),
})


# Icônes dont les maquettes ont besoin en plus du sprite (signalées « hors sprite » dans la bibliothèque)
ICONES_MAQUETTES = ["search", "shopping-cart", "user", "menu", "heart", "star", "map-pin", "calendar", "funnel", "package", "truck",
                    "phone", "layout-grid", "rows-3", "person-standing", "check", "minus", "arrow-right", "arrow-left", "clock", "play",
                    "pause", "x", "bell", "lock", "eye", "sliders-horizontal", "circle-play", "chevron-up", "list", "tag", "shield-check",
                    "award", "users", "bike", "car", "wrench", "fuel", "gauge", "zap", "globe", "newspaper", "chart-column", "file-text",
                    "receipt", "clipboard-list", "house", "route", "flag", "trophy", "timer", "circle-user", "credit-card", "headset",
                    "message-circle", "sun", "leaf", "waves", "camera", "code", "linkedin", "github", "download", "share-2", "log-out",
                    "settings", "repeat", "warehouse", "box", "scan-barcode", "qr-code", "info", "printer", "quote", "images", "filter",
                    "maximize-2", "mouse-pointer-click", "hand-heart", "graduation-cap", "briefcase"]


def icones_catalogue(noms):
    for nom in sorted(noms):
        groupe = "Icône" if nom in icones.sprite() else "Icône hors sprite"
        CATALOGUE[f"{groupe}/{nom}"] = (icone_seule, {"nom_icone": nom})


icones_catalogue(set(icones.sprite()) | set(ICONES_MAQUETTES))


def nom_icone(nom):
    nom_complet = f"{'Icône' if nom in icones.sprite() else 'Icône hors sprite'}/{nom}"
    if nom_complet not in CATALOGUE:
        raise ValueError(f"icône « {nom} » absente de la bibliothèque : l'ajouter à ICONES_MAQUETTES puis relancer bibliotheque.py")
    return nom_complet


# ---------- Sérialisation Penpot ----------

def id_principal(composant, chemin=""):
    return str(uuid.uuid5(ESPACE, f"{composant}#{chemin}"))


def id_composant(composant):
    return str(uuid.uuid5(ESPACE, f"composant:{composant}"))


def couleur(v, c):
    return c if c is None or c.startswith("#") else v[c]


def _remplissage(v, c, opacite=1):
    return [] if c is None else [{"fillColor": couleur(v, c), "fillOpacity": opacite}]


def _jetons(n):
    j = {}
    if n.fond and not n.fond.startswith("#"):
        j["fill"] = n.fond
    if n.trait and not n.trait.startswith("#") and n.type != "icone":
        j["strokeColor"] = n.trait
    if isinstance(n.rayon, str):
        j.update({k: n.rayon for k in ("r1", "r2", "r3", "r4")})
    return j


def objets(n, v, ox, oy, parent, cadre, ids, chemin="", medias=None):
    """Arbre → objets Penpot (positions absolues). ids(chemin) donne l'id de chaque nœud."""
    x, y = ox + n.x, oy + n.y
    chemin = f"{chemin}/{n.nom}"
    mon_id = ids(chemin)
    base = {"id": mon_id, "name": n.nom, **geo(x, y, n.l, n.h), "parentId": parent, "frameId": cadre, "strokes": []}
    jetons = _jetons(n)
    rayon = chartes.px(v[n.rayon]) if isinstance(n.rayon, str) else (n.rayon or 0)
    if n.type == "texte":
        paragraphe = []
        for s in n.segments:
            paragraphe.append({"text": s["texte"], "fontId": POLICE, "fontFamily": POLICE, "fontVariantId": "bold" if s["graisse"] >= 600 else "regular",
                               "fontSize": str(s["taille"]), "fontWeight": str(s["graisse"]), "fontStyle": "normal", "lineHeight": str(n.interligne),
                               "letterSpacing": "0", "textAlign": n.align, "textDecoration": "underline" if s["souligne"] else "none",
                               "fills": [{"fillColor": couleur(v, s["couleur"]), "fillOpacity": 1}]})
        style = {k: val for k, val in paragraphe[0].items() if k not in ("text", "textDecoration")}
        couleurs = {s["couleur"] for s in n.segments}
        if len(couleurs) == 1 and not next(iter(couleurs)).startswith("#"):
            jetons["fill"] = next(iter(couleurs))
        obj = {**base, "type": "text", "growType": "fixed", "fills": [], "appliedTokens": jetons,
               "content": {"type": "root", "children": [{"type": "paragraph-set", "children": [{"type": "paragraph", "children": paragraphe, **style}]}]}}
        return [obj]
    if n.type == "icone":
        k = n.l / 24
        contenu, xs, ys = [], [], []
        for c in icones.traces(n.icone):
            pts = [(x + c[i] * k, y + c[i + 1] * k) for i in range(1, len(c), 2)]
            xs += [p[0] for p in pts]
            ys += [p[1] for p in pts]
            if c[0] == "M":
                contenu.append({"command": "move-to", "params": {"x": pts[0][0], "y": pts[0][1]}})
            elif c[0] == "L":
                contenu.append({"command": "line-to", "params": {"x": pts[0][0], "y": pts[0][1]}})
            elif c[0] == "C":
                contenu.append({"command": "curve-to", "params": {"c1x": pts[0][0], "c1y": pts[0][1], "c2x": pts[1][0], "c2y": pts[1][1],
                                                                  "x": pts[2][0], "y": pts[2][1]}})
            else:
                contenu.append({"command": "close-path", "params": {}})
        bx, by = min(xs), min(ys)
        return [{**base, **geo(bx, by, max(xs) - bx or 1, max(ys) - by or 1), "type": "path", "content": contenu, "fills": [],
                 "appliedTokens": {} if n.trait.startswith("#") else {"strokeColor": n.trait},
                 "strokes": [{"strokeColor": couleur(v, n.trait), "strokeOpacity": 1, "strokeWidth": 2 * k, "strokeAlignment": "center",
                              "strokeStyle": "solid", "strokeCapStart": "round", "strokeCapEnd": "round"}]}]
    traits = [] if n.trait is None else [{"strokeColor": couleur(v, n.trait), "strokeOpacity": 1, "strokeWidth": n.epaisseur,
                                          "strokeAlignment": "inner", "strokeStyle": "solid"}]
    remplissage = _remplissage(v, n.fond, n.opacite)
    if getattr(n, "image", None) and medias:
        m = medias[n.image]
        remplissage = [{"fillOpacity": 1, "fillImage": {"id": m["id"], "width": m["width"], "height": m["height"], "mtype": m["mtype"],
                                                        "name": m["name"], "keepAspectRatio": True}}]
        jetons.pop("fill", None)
    commun = {**base, "fills": remplissage, "strokes": traits, "appliedTokens": jetons, **{k: rayon for k in ("r1", "r2", "r3", "r4")}}
    if n.type == "rect":
        return [{**commun, "type": "rect"}]
    enfants = []
    for e in n.enfants:
        enfants += objets(e, v, x, y, mon_id, mon_id, ids, chemin, medias)
    return [{**commun, "type": "frame", "shapes": [e["id"] for e in enfants if e["parentId"] == mon_id], "clipContent": False}] + enfants


def principal(composant, x, y, fichier, v):
    fn, params = CATALOGUE[composant]
    objs = objets(fn(**params), v, x, y, "00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000000",
                  lambda c: id_principal(composant, c))
    objs[0].update({"name": composant.split("/")[-1], "mainInstance": True, "componentRoot": True,
                    "componentId": id_composant(composant), "componentFile": fichier})
    return objs


def copie(composant, x, y, parent, cadre, fichier_bibli, v, medias=None, nom=None, **params):
    """Copie liée d'un composant : mêmes chemins que le principal, ids neufs, shapeRef vers le principal.
    Les écarts au principal (texte, taille, couleur) sont déclarés comme surcharges (touched)."""
    fn, defauts = CATALOGUE[composant]
    arbre = fn(**{**defauts, **params})
    ref = {}
    objs = objets(arbre, v, x, y, parent, cadre, lambda c: ref.setdefault(c, str(uuid.uuid4())), medias=medias)
    ref_principal = {o["id"]: o for o in objets(fn(**defauts), chartes.valeurs("defaut"), 0, 0, "", "", lambda c: id_principal(composant, c))}
    inverse = {v_: k for k, v_ in ref.items()}
    for o in objs:
        _rattacher_jetons(o, ref_principal.get(id_principal(composant, inverse[o["id"]]), {}), v)
        id_p = id_principal(composant, inverse[o["id"]])
        if id_p not in ref_principal:
            raise ValueError(f"{composant} : « {inverse[o['id']]} » n'existe pas dans le principal, utiliser un autre composant")
        o["shapeRef"] = id_p
        p = ref_principal[id_p]
        touches = {"fill-group", "stroke-group"}
        if o.get("content") != p.get("content") and o["type"] == "text":
            # Groupes de Penpot 2.18 (app.common.types.component, logic.libraries) : content-group, précisé par le texte et/ou le style
            touches.add("content-group")
            if _textes(o["content"]) != _textes(p["content"]):
                touches.add("text-content-text")
            if _sans_textes(o["content"]) != _sans_textes(p["content"]):
                touches.add("text-content-attribute")
        if (o["width"], o["height"]) != (p["width"], p["height"]):
            touches.add("geometry-group")
        o["touched"] = sorted(touches)
    objs[0].update({"name": nom or composant.split("/")[-1], "componentRoot": True, "componentId": id_composant(composant),
                    "componentFile": fichier_bibli})
    if nom and nom != composant.split("/")[-1]:
        objs[0]["touched"] = sorted(set(objs[0]["touched"]) | {"name-group"})
    return objs


def _textes(contenu):
    """Textes d'un contenu de texte Penpot, dans l'ordre."""
    return [contenu["text"]] if "text" in contenu else [t for c in contenu.get("children", []) for t in _textes(c)]


def _sans_textes(contenu):
    """Le même contenu sans ses textes : la mise en forme seule."""
    return {k: ([_sans_textes(c) for c in v] if k == "children" else v) for k, v in contenu.items() if k != "text"}


def _rattacher_jetons(o, p, v):
    """Couleur imposée égale à la valeur d'un token de la charte : on garde le lien au token du principal."""
    for attr, cle in (("fill", "fills"), ("strokeColor", "strokes")):
        jeton = p.get("appliedTokens", {}).get(attr)
        if not jeton or attr in o.get("appliedTokens", {}):
            continue
        if o["type"] == "text":
            feuilles = o["content"]["children"][0]["children"][0]["children"]
            couleurs = {c["fillColor"].lower() for f in feuilles for c in f["fills"]}
        else:
            couleurs = {c.get("fillColor" if cle == "fills" else "strokeColor", "").lower() for c in o.get(cle, [])}
        if len(couleurs) != 1:
            continue
        c = next(iter(couleurs))
        candidats = [jeton] + [k for k in v if k.startswith("color.") and k != jeton]
        trouve = next((k for k in candidats if str(v[k]).lower() == c), None)
        if trouve:
            o.setdefault("appliedTokens", {})[attr] = trouve


def taille(composant, **params):
    fn, defauts = CATALOGUE[composant]
    a = fn(**{**defauts, **params})
    return a.l, a.h


# ---------- Tokens ----------

TYPES = {"color": "color", "space": "spacing", "size": "sizing", "radius": "borderRadius", "font.size": "fontSize",
         "font.weight": "fontWeight"}


def type_token(nom):
    for prefixe, t in TYPES.items():
        if nom.startswith(prefixe + "."):
            return t
    return None


def valeur_token(nom, val):
    if nom.startswith("color.") and val.startswith("rgb("):
        r, g, b, _, a = val[4:-1].split()
        return f"#{int(r):02x}{int(g):02x}{int(b):02x}{round(float(a) * 255):02x}"
    return str(val).removesuffix("px")


def changements_tokens(actif):
    """Jeux « base » (boilerplates-ui) et « charte/<clé> », un thème « Charte/<clé> » par charte, `actif` activé."""
    changes = []

    def jeu(nom, valeurs):
        id_jeu = str(uuid.uuid5(ESPACE, f"jeu:{nom}"))
        changes.append({"type": "set-token-set", "id": id_jeu, "attrs": {"id": id_jeu, "name": nom}})
        for k, val in valeurs.items():
            if type_token(k):
                t = str(uuid.uuid5(ESPACE, f"token:{nom}:{k}"))
                changes.append({"type": "set-token", "setId": id_jeu, "tokenId": t,
                                "attrs": {"id": t, "name": k, "type": type_token(k), "value": valeur_token(k, val)}})
    jeu("base", chartes.base())
    for c, surcharges in chartes.CHARTES.items():
        if surcharges:
            jeu(f"charte/{c}", surcharges)
        th = str(uuid.uuid5(ESPACE, f"theme:{c}"))
        changes.append({"type": "set-token-theme", "id": th,
                        "attrs": {"id": th, "name": c, "group": "Charte", "sets": ["base"] + ([f"charte/{c}"] if surcharges else [])}})
    changes.append({"type": "set-active-token-themes", "themePaths": [f"Charte/{actif}"]})
    return changes


def elements(n, v, ox=0, oy=0):
    """Arbre → éléments de l'aperçu HTML (couleurs résolues)."""
    x, y = ox + n.x, oy + n.y
    if n.type == "texte":
        s0 = n.segments[0]
        return [{"t": "texte", "nom": n.nom, "x": x, "y": y, "l": n.l, "h": n.h, "txt": "".join(s["texte"] for s in n.segments),
                 "taille": s0["taille"], "graisse": s0["graisse"], "c": couleur(v, s0["couleur"]), "align": n.align, "interligne": n.interligne}]
    if n.type == "icone":
        return [{"t": "icone_brute", "nom": n.nom, "icone": n.icone, "x": x, "y": y, "l": n.l, "h": n.h, "c": couleur(v, n.trait), "ep": 2}]
    rayon = chartes.px(v[n.rayon]) if isinstance(n.rayon, str) else (n.rayon or 0)
    sortie = [] if n.fond is None and n.trait is None else [
        {"t": "rect", "nom": n.nom, "x": x, "y": y, "l": n.l, "h": n.h, "c": couleur(v, n.fond) or "transparent", "r": min(rayon, n.h / 2),
         "b": couleur(v, n.trait), "o": n.opacite}]
    for e in n.enfants:
        sortie += elements(e, v, x, y)
    return sortie
