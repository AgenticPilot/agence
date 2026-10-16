"""Maquettes décrites en Python, poussées dans Penpot (RPC) ou rendues en HTML pour contrôle visuel."""
import functools
import html
import json
import os
import urllib.error
import urllib.request
import uuid

import icones

from PIL import Image, ImageFont

PENPOT = os.environ.get("PENPOT_URL", "http://127.0.0.1:9001")
EQUIPE = "agence"
RACINE = "00000000-0000-0000-0000-000000000000"
ICI = os.path.dirname(os.path.abspath(__file__))
POLICE = "sourcesanspro"
# Aperçu HTML avec la police que Penpot utilise (copiée de son conteneur), pour des retours à la ligne identiques
POLICES_CSS = "".join(f"@font-face{{font-family:sourcesanspro;font-weight:{g};src:url(file://{ICI}/polices/sourcesanspro-{n}.ttf)}}"
                      for g, n in ((400, "regular"), (700, "bold")))


@functools.cache
def police(graisse, taille):
    return ImageFont.truetype(os.path.join(ICI, "polices", f"sourcesanspro-{'bold' if graisse >= 600 else 'regular'}.ttf"), taille)


MESURES = os.path.join(ICI, "mesures.json")
A_MESURER = {}


@functools.cache
def _mesures():
    return json.load(open(MESURES)) if os.path.exists(MESURES) else {}


def _cle(txt, largeur, taille, graisse, interligne):
    return f"{taille}|{graisse}|{round(largeur, 2)}|{interligne}|{txt}"


def nb_lignes(txt, largeur, taille, graisse, interligne=1.3):
    """Nombre de lignes rendu par Penpot, mesuré par mesure.cjs (son balisage de texte dans Chrome, police copiée de son conteneur).
    Texte pas encore mesuré : estimation Pillow et texte noté dans A_MESURER, generer.py mesure puis recalcule les pages."""
    cle = _cle(txt, largeur, taille, graisse, interligne)
    if cle in _mesures():
        return _mesures()[cle]
    A_MESURER[cle] = {"txt": txt, "l": round(largeur, 2), "taille": taille, "graisse": graisse, "il": interligne}
    f, total = police(graisse, taille), 0
    for paragraphe in txt.split("\n"):
        ligne, n = "", 1
        for mot in paragraphe.split(" "):
            essai = f"{ligne} {mot}".strip()
            if ligne and f.getlength(essai) > largeur:
                ligne, n = mot, n + 1
            else:
                ligne = essai
        total += n
    return total


def mesurer():
    """Mesure dans Chrome les textes de A_MESURER et les ajoute à mesures.json. Renvoie le nombre de textes mesurés."""
    import subprocess
    import tempfile
    if not A_MESURER:
        return 0
    cles, textes = list(A_MESURER), list(A_MESURER.values())
    with tempfile.TemporaryDirectory() as d:
        entree, sortie = os.path.join(d, "textes.json"), os.path.join(d, "lignes.json")
        json.dump(textes, open(entree, "w"))
        subprocess.run(["node", os.path.join(ICI, "mesure.cjs"), entree, sortie], check=True,
                       env={**os.environ, "PLAYWRIGHT": os.environ.get("PLAYWRIGHT", os.path.join(ICI, "node_modules", "playwright"))})
        lignes = json.load(open(sortie))
    mesures = {**_mesures(), **dict(zip(cles, lignes))}
    json.dump(mesures, open(MESURES, "w"), ensure_ascii=False, indent=0, sort_keys=True)
    _mesures.cache_clear()
    A_MESURER.clear()
    return len(cles)


class Ecran:
    def __init__(self, nom, largeur, fond="#FFFFFF"):
        self.nom, self.largeur, self.fond, self.elements, self.y = nom, largeur, fond, [], 0

    @property
    def hauteur(self):
        return max((e["y"] + e["h"] for e in self.elements), default=0)

    def rect(self, nom, x, y, l, h, couleur, rayon=0, bordure=None, opacite=1):
        self.elements.append({"t": "rect", "nom": nom, "x": x, "y": y, "l": l, "h": h, "c": couleur, "r": rayon, "b": bordure, "o": opacite})

    def texte(self, txt, x, y, l, taille=16, graisse=400, couleur="#111111", align="left", interligne=1.3):
        h = round(nb_lignes(txt, l, taille, graisse, interligne) * taille * interligne)
        self.elements.append({"t": "texte", "nom": txt[:40], "x": x, "y": y, "l": l, "h": h, "txt": txt, "taille": taille,
                              "graisse": graisse, "c": couleur, "align": align, "interligne": interligne})
        return h

    def instance(self, composant, x, y, nom=None, **params):
        """Copie liée d'un composant de la bibliothèque (bibli.CATALOGUE). Renvoie sa largeur et sa hauteur."""
        import bibli
        l, h = bibli.taille(composant, **params)
        self.elements.append({"t": "instance", "nom": nom or composant, "comp": composant, "x": x, "y": y, "l": l, "h": h, "params": params})
        return l, h

    def icone(self, nom, x, y, taille, couleur):
        """Icône du sprite (ou hors sprite, signalée) : copie du composant icône de la bibliothèque."""
        import bibli
        return self.instance(bibli.nom_icone(nom), x, y, nom=f"Icône {nom}", nom_icone=nom, taille=taille, couleur=couleur)

    def image(self, nom, x, y, l, h, chemin, rayon=0):
        self.elements.append({"t": "image", "nom": nom, "x": x, "y": y, "l": l, "h": h, "src": chemin, "r": rayon})


# ---------- Rendu HTML (contrôle) ----------

def html_ecran(e, imbrique=False):
    morceaux = []
    for el in e.elements:
        s = f"left:{el['x']}px;top:{el['y']}px;width:{el['l']}px;height:{el['h']}px;"
        if el["t"] == "rect":
            bord = f"box-sizing:border-box;border:1px solid {el['b']};" if el.get("b") else ""
            morceaux.append(f'<div style="{s}background:{el["c"]};opacity:{el.get("o", 1)};border-radius:{el["r"]}px;{bord}"></div>')
        elif el["t"] == "image":
            morceaux.append(f'<img src="file://{el["src"]}" style="{s}object-fit:cover;border-radius:{el["r"]}px">')
        elif el["t"] == "instance":
            import bibli
            fn, defauts = bibli.CATALOGUE[el["comp"]]
            sous = Ecran("", 0)
            sous.elements = bibli.elements(fn(**{**defauts, **el["params"]}), html_ecran.valeurs, el["x"], el["y"])
            morceaux.append(html_ecran(sous, imbrique=True))
        elif el["t"] == "icone_brute":
            morceaux.append(f'<div style="{s}color:{el["c"]}">{icones.svg(el["icone"]).replace("<svg ", f"<svg width={el['l']} height={el['l']} ")}</div>')
        else:
            morceaux.append(f'<div style="{s}font:{el["graisse"]} {el["taille"]}px/{el["interligne"]} sourcesanspro,sans-serif;'
                            f'color:{el["c"]};text-align:{el["align"]};white-space:pre-line">{html.escape(el["txt"])}</div>')
    if imbrique:
        return "".join(morceaux)
    return (f'<div style="position:relative;width:{e.largeur}px;height:{e.hauteur}px;background:{e.fond};overflow:hidden">'
            f'<style>{POLICES_CSS}div,img{{position:absolute}}</style>{"".join(morceaux)}</div>')


def apercu(pages, dossier, charte="defaut"):
    import chartes
    html_ecran.valeurs = chartes.valeurs(charte)
    os.makedirs(dossier, exist_ok=True)
    chemins = []
    for nom_page, ecrans in pages:
        for e in ecrans:
            chemin = os.path.join(dossier, f"{nom_page}-{e.nom}.html".replace(" ", "_"))
            with open(chemin, "w") as f:
                f.write(f'<!doctype html><meta charset="utf-8"><body style="margin:0">{html_ecran(e)}</body>')
            chemins.append((chemin, e.largeur, e.hauteur))
    return chemins


# ---------- Penpot ----------

JETON = None


def rpc(commande, corps):
    global JETON
    JETON = JETON or open(os.path.expanduser("~/.config/penpot/jeton")).read().strip()
    req = urllib.request.Request(f"{PENPOT}/api/rpc/command/{commande}", method="POST", data=json.dumps(corps).encode(), headers={
        "Authorization": f"Token {JETON}", "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            corps = r.read()
            return json.loads(corps) if corps else None
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Penpot {e.code} sur {commande} : {e.read()[:500].decode(errors='replace')}")


def transit(commande, corps):
    """rpc avec un corps déjà encodé en transit : nécessaire quand une valeur doit arriver typée (uuid, rectangle, point, matrice),
    par exemple l'opération « set » d'un mod-obj, que le JSON simple laisse en chaîne et que Penpot refuse."""
    global JETON
    JETON = JETON or open(os.path.expanduser("~/.config/penpot/jeton")).read().strip()
    req = urllib.request.Request(f"{PENPOT}/api/rpc/command/{commande}", method="POST", data=json.dumps(corps).encode(), headers={
        "Authorization": f"Token {JETON}", "Content-Type": "application/transit+json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            r.read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Penpot {e.code} sur {commande} : {e.read()[:500].decode(errors='replace')}")


def envoyer_image(fichier, chemin):
    limite = uuid.uuid4().hex
    mtype = "image/png" if chemin.endswith(".png") else "image/jpeg"
    champs = {"file-id": fichier, "is-local": "true", "name": os.path.basename(chemin)}
    corps = b"".join(f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode() for k, v in champs.items())
    corps += (f"--{limite}\r\nContent-Disposition: form-data; name=\"content\"; filename=\"{os.path.basename(chemin)}\"\r\n"
              f"Content-Type: {mtype}\r\n\r\n").encode() + open(chemin, "rb").read() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(f"{PENPOT}/api/rpc/command/upload-file-media-object", method="POST", data=corps, headers={
        "Authorization": f"Token {JETON}", "Content-Type": f"multipart/form-data; boundary={limite}", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def geo(x, y, l, h):
    return {"x": x, "y": y, "width": l, "height": h, "rotation": 0,
            "selrect": {"x": x, "y": y, "width": l, "height": h, "x1": x, "y1": y, "x2": x + l, "y2": y + h},
            "points": [{"x": x, "y": y}, {"x": x + l, "y": y}, {"x": x + l, "y": y + h}, {"x": x, "y": y + h}],
            "transform": {"a": 1, "b": 0, "c": 0, "d": 1, "e": 0, "f": 0},
            "transformInverse": {"a": 1, "b": 0, "c": 0, "d": 1, "e": 0, "f": 0}}


def feuille(el, segment):
    return {"text": segment, "fontId": POLICE, "fontFamily": POLICE, "fontVariantId": "bold" if el["graisse"] >= 600 else "regular",
            "fontSize": str(el["taille"]), "fontWeight": str(el["graisse"]), "fontStyle": "normal", "lineHeight": str(el["interligne"]),
            "letterSpacing": "0", "textAlign": el["align"], "fills": [{"fillColor": el["c"], "fillOpacity": 1}]}


def objet(el, ox, oy, cadre, medias):
    x, y = ox + el["x"], oy + el["y"]
    base = {"id": str(uuid.uuid4()), "name": el["nom"], **geo(x, y, el["l"], el["h"]), "parentId": cadre, "frameId": cadre, "strokes": []}
    if el["t"] == "texte":
        paragraphes = [{"type": "paragraph", "children": [feuille(el, p or " ")], **{k: v for k, v in feuille(el, "").items() if k != "text"}}
                       for p in el["txt"].split("\n")]
        return {**base, "type": "text", "growType": "fixed", "fills": [],
                "content": {"type": "root", "children": [{"type": "paragraph-set", "children": paragraphes}]}}
    rayon = {k: el.get("r", 0) for k in ("r1", "r2", "r3", "r4")}
    if el["t"] == "image":
        m = medias[el["src"]]
        remplissage = {"fillOpacity": 1, "fillImage": {"id": m["id"], "width": m["width"], "height": m["height"], "mtype": m["mtype"],
                                                       "name": m["name"], "keepAspectRatio": True}}
        return {**base, "type": "rect", **rayon, "fills": [remplissage]}
    if el.get("b"):
        base["strokes"] = [{"strokeColor": el["b"], "strokeOpacity": 1, "strokeWidth": 1, "strokeAlignment": "inner", "strokeStyle": "solid"}]
    return {**base, "type": "rect", **rayon, "fills": [{"fillColor": el["c"], "fillOpacity": el.get("o", 1)}]}


def penpot(nom_fichier, pages, charte="defaut", miniature=None):
    """miniature : (page, écran) du cadre montré en aperçu dans le tableau de bord (sinon le premier cadre de la première page)."""
    import bibli
    import bibliotheque
    import chartes
    valeurs = chartes.valeurs(charte)
    id_bibli = bibliotheque.fichier()
    equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == EQUIPE)
    # Un projet par client, au nom de son fichier (celui que crée `client nouveau` dans le dépôt agence)
    projet = next((p["id"] for p in rpc("get-projects", {"teamId": equipe}) if p["name"] == nom_fichier and not p.get("deletedAt")), None) \
        or rpc("create-project", {"teamId": equipe, "name": nom_fichier})["id"]
    for f in rpc("get-project-files", {"projectId": projet}):
        if f["name"] == nom_fichier:
            rpc("delete-file", {"id": f["id"]})
    f = rpc("create-file", {"projectId": projet, "name": nom_fichier})
    fid, premiere = f["id"], f["data"]["pages"][0]
    rpc("link-file-to-library", {"fileId": fid, "libraryId": id_bibli})

    medias = {}
    for _, ecrans in pages:
        for e in ecrans:
            for el in e.elements:
                if el["t"] == "image" and el["src"] not in medias:
                    medias[el["src"]] = envoyer_image(fid, el["src"])

    revn = f["revn"]
    for i, (nom_page, ecrans) in enumerate(pages):
        if i == 0:
            id_page = premiere
            changes = bibli.changements_tokens(charte) + [{"type": "mod-page", "id": premiere, "name": nom_page}]
        else:
            id_page = str(uuid.uuid4())
            changes = [{"type": "add-page", "id": id_page, "name": nom_page}]
        x = 0
        for e in ecrans:
            cadre = {"id": str(uuid.uuid4()), "type": "frame", "name": e.nom, **geo(x, 0, e.largeur, e.hauteur), "parentId": RACINE,
                     "frameId": RACINE, "fills": [{"fillColor": e.fond, "fillOpacity": 1}], "strokes": [], "shapes": []}
            if miniature == (nom_page, e.nom):
                cadre["useForThumbnail"] = True
            objets = [cadre]
            for el in e.elements:
                if el["t"] == "instance":
                    objets += bibli.copie(el["comp"], x + el["x"], el["y"], cadre["id"], cadre["id"], id_bibli, valeurs, medias, el["nom"],
                                          **el["params"])
                else:
                    objets.append(objet(el, x, 0, cadre["id"], medias))
            changes += [{"type": "add-obj", "id": o["id"], "pageId": id_page, "frameId": o["frameId"], "parentId": o["parentId"], "obj": o}
                        for o in objets]
            x += e.largeur + 120
        rpc("update-file", {"id": fid, "sessionId": str(uuid.uuid4()), "revn": revn, "vern": f.get("vern", 0), "changes": changes})
        revn += 1
    return f"{PENPOT}/#/workspace?team-id={equipe}&file-id={fid}&page-id={premiere}"


def taille_image(chemin):
    with Image.open(chemin) as im:
        return im.size
