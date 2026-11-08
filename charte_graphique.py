"""Planche « Charte graphique » d'un site : palette, typographie, espacements et rayons de sa charte, et composants de la
bibliothèque que ses pages instancient."""
import bibli
import chartes
from maquette import POLICE, Ecran

M, L = 120, 1200
NIVEAUX = ((7, "AAA"), (4.5, "AA"), (3, "AA grand texte"), (0, "insuffisant"))


def texte_prevu(nom, v):
    """(fond, texte) du couple mesuré : X et color.on-X, une surface et color.text, sinon la couleur en texte sur color.surface.
    fond None : texte posé sur une image, sans fond défini."""
    court = nom.removeprefix("color.")
    if f"color.on-{court}" in v:
        return nom, f"color.on-{court}"
    if court.startswith("on-"):
        fond = "color." + court.removeprefix("on-")
        return (fond if fond in v else None), nom
    if "surface" in court:
        return nom, "color.text"
    return "color.surface", nom


def section(e, v, titre):
    e.y += 72
    e.rect(f"Filet {titre}", M, e.y, L, 1, v["color.border-subtle"])
    e.y += 32
    e.y += e.texte(titre, M, e.y, L, 28, 700, v["color.text"]) + 24


def sous_titre(e, v, titre):
    e.y += e.texte(titre, M, e.y, L, 18, 700, v["color.text"]) + 16


def nuancier(e, v, noms):
    l, ecart = 220, 25
    for i, nom in enumerate(noms):
        x, y = M + (i % 5) * (l + ecart), e.y + (i // 5) * 208
        e.rect(nom, x, y, l, 72, v[nom], rayon=8, bordure=v["color.border-subtle"])
        fond, texte = texte_prevu(nom, v)
        if fond:
            ratio = chartes.contraste(v[fond], v[texte])
            niveau = next(n for seuil, n in NIVEAUX if ratio >= seuil)
            e.rect(f"{fond} / {texte}", x, y + 80, l, 36, v[fond], rayon=8, bordure=v["color.border-subtle"])
            e.texte("Aa", x + 12, y + 86, 40, 18, 700, v[texte])
            e.texte(f"{ratio:.1f}:1 {niveau}", x + 52, y + 89, l - 64, 14, 700, v[texte], "right")
            paire = f"texte {texte}" if fond == nom else f"sur {fond}"
        else:
            paire = "texte sur image, sans fond défini"
        e.texte(nom, x, y + 124, l, 14, 700, v["color.text"])
        e.texte(v[nom], x, y + 144, l, 14, 400, v["color.text-muted"])
        e.texte(paire, x, y + 164, l, 12, 400, v["color.text-muted"])
    e.y += (len(noms) + 4) // 5 * 208 - 24


def typographie(e, v, textes):
    sous_titre(e, v, "Familles")
    e.y += e.texte(f"Token font.family : {v['font.family']}", M, e.y, L, 16, 400, v["color.text"]) + 8
    e.y += e.texte(f"Police des maquettes : {POLICE} (celle de Penpot, reprise par l'aperçu HTML)", M, e.y, L, 16, 400, v["color.text"]) + 32
    sous_titre(e, v, "Échelle des tailles (tokens)")
    for nom in (k for k in v if k.startswith("font.size.")):
        e.texte(f"{nom.removeprefix('font.size.')} · {v[nom]}", M, e.y + 4, 200, 14, 400, v["color.text-muted"])
        e.y += e.texte("Portez ce vieux whisky au juge blond", M + 220, e.y, L - 220, round(chartes.px(v[nom])), 400, v["color.text"]) + 12
    e.y += 20
    sous_titre(e, v, "Graisses (tokens)")
    graisses = [(k.removeprefix("font.weight."), int(v[k])) for k in v if k.startswith("font.weight.")]
    for i, (nom, g) in enumerate(graisses):
        e.texte(f"{nom} {g}", M + i * 300, e.y, 280, 20, g, v["color.text"])
    e.y += 52
    sous_titre(e, v, "Utilisées par la maquette")
    tailles = sorted({t for t, _ in textes})
    e.y += e.texte(f"Tailles : {', '.join(f'{t} px' for t in tailles)}", M, e.y, L, 16, 400, v["color.text"]) + 16
    for i, g in enumerate(sorted({g for _, g in textes})):
        e.texte(f"Graisse {g}", M + i * 240, e.y, 220, 20, g, v["color.text"])
    e.y += 26


def espacements(e, v):
    sous_titre(e, v, "Espacements")
    for nom in (k for k in v if k.startswith("space.")):
        e.texte(f"{nom} · {v[nom]}", M, e.y, 200, 14, 400, v["color.text-muted"])
        e.rect(nom, M + 220, e.y + 1, chartes.px(v[nom]), 16, v["color.primary"])
        e.y += 28
    e.y += 24
    sous_titre(e, v, "Rayons")
    for i, nom in enumerate(k for k in v if k.startswith("radius.")):
        x = M + i * 200
        e.rect(nom, x, e.y, 80, 80, v["color.primary-surface"], rayon=min(chartes.px(v[nom]), 40), bordure=v["color.primary"])
        e.texte(f"{nom} · {v[nom]}", x, e.y + 92, 180, 14, 400, v["color.text-muted"])
    e.y += 112


def composants(e, v, utilises):
    familles = {}
    for comp in (c for c in bibli.CATALOGUE if c in utilises):
        familles.setdefault(comp.split("/")[0], []).append(comp)
    for famille, comps in familles.items():
        sous_titre(e, v, famille)
        icones = famille.startswith("Icône")
        x, haut = M, 0
        for comp in comps:
            l, h = bibli.taille(comp)
            case = 100 if icones else max(l, 140)
            if x + case > M + L:
                e.y += haut + 24
                x, haut = M, 0
            e.instance(comp, x + (case - l) // 2 if icones else x, e.y, nom=comp)
            hl = e.texte(comp.split("/")[-1], x, e.y + h + 8, case, 12 if icones else 14, 400, v["color.text-muted"],
                         "center" if icones else "left")
            x += case + (8 if icones else 32)
            haut = max(haut, h + 8 + hl)
        e.y += haut + 32


def page(nom, pages, charte):
    v = chartes.valeurs(charte)
    textes, utilises = set(), set()
    for _, ecrans in pages:
        for el in (el for ec in ecrans for el in ec.elements):
            if el["t"] == "texte":
                textes.add((el["taille"], el["graisse"]))
            elif el["t"] == "instance":
                utilises.add(el["comp"])
                fn, defauts = bibli.CATALOGUE[el["comp"]]
                textes |= {(s["taille"], s["graisse"]) for s in bibli.elements(fn(**{**defauts, **el["params"]}), v) if s["t"] == "texte"}
    e = Ecran("Planche", 1440, v["color.surface"])
    e.y = 80
    e.y += e.texte(f"Charte graphique · {nom}", M, e.y, L, 40, 700, v["color.text"]) + 8
    e.y += e.texte(f"Thème Charte/{charte} : tokens de boilerplates-ui, surchargés par chartes.py", M, e.y, L, 18, 400, v["color.text-muted"])
    couleurs = [k for k in v if k.startswith("color.") and str(v[k]).startswith("#")]
    section(e, v, "Palette")
    if chartes.CHARTES[charte]:
        sous_titre(e, v, "Couleurs de la charte")
        nuancier(e, v, [k for k in couleurs if k in chartes.CHARTES[charte]])
        e.y += 40
    sous_titre(e, v, "Couleurs de base (boilerplates-ui)")
    nuancier(e, v, [k for k in couleurs if k not in chartes.CHARTES[charte]])
    section(e, v, "Typographie")
    typographie(e, v, textes)
    section(e, v, "Espacements et rayons")
    espacements(e, v)
    section(e, v, "Composants utilisés")
    composants(e, v, utilises)
    e.elements.insert(0, {"t": "rect", "nom": "Fond", "x": 0, "y": 0, "l": 1440, "h": e.y + 48, "c": v["color.surface"], "r": 0, "b": None, "o": 1})
    return "Charte graphique", [e]
