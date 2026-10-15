"""Icônes du sprite de boilerplates-ui (packages/css/icons/icons.svg) converties en tracés absolus pour Penpot et l'aperçu HTML.
Une icône absente du sprite est lue dans le paquet @iconify-json/lucide (source du sprite) et signalée : elle est à ajouter à icons.json."""
import functools
import json
import math
import os
import re
import xml.etree.ElementTree as ET

ICI = os.path.dirname(os.path.abspath(__file__))
UI = os.environ.get("BOILERPLATES_UI", os.path.expanduser("~/Applications/boilerplates-ui"))
MANQUANTES = set()


@functools.cache
def sprite():
    racine = ET.parse(os.path.join(UI, "packages/css/icons/icons.svg")).getroot()
    return {s.get("id"): "".join(ET.tostring(e, encoding="unicode") for e in s) for s in racine.iter("{http://www.w3.org/2000/svg}symbol")}


@functools.cache
def lucide():
    return json.load(open(os.path.join(ICI, "node_modules/@iconify-json/lucide/icons.json")))["icons"]


def corps(nom):
    if nom in sprite():
        return sprite()[nom]
    MANQUANTES.add(nom)
    return lucide()[nom]["body"]


def _arc_en_courbes(x1, y1, rx, ry, phi, grand, sens, x2, y2):
    """Arc elliptique SVG → courbes de Bézier cubiques (méthode du centre, SVG 1.1 annexe F.6)."""
    if rx == 0 or ry == 0:
        return [("L", x2, y2)]
    phi = math.radians(phi)
    cp, sp = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = cp * dx + sp * dy, -sp * dx + cp * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2
    coef = math.sqrt(max(0, num / (rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2))) * (-1 if grand == sens else 1)
    cxp, cyp = coef * rx * y1p / ry, -coef * ry * x1p / rx
    cx, cy = cp * cxp - sp * cyp + (x1 + x2) / 2, sp * cxp + cp * cyp + (y1 + y2) / 2

    def angle(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a
    t1 = angle(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = angle((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not sens and dt > 0:
        dt -= 2 * math.pi
    elif sens and dt < 0:
        dt += 2 * math.pi
    n = max(1, math.ceil(abs(dt) / (math.pi / 2)))
    pas = dt / n
    k = 4 / 3 * math.tan(pas / 4)
    sortie = []
    for i in range(n):
        a1, a2 = t1 + i * pas, t1 + (i + 1) * pas

        def point(a, d=0):
            x, y = rx * math.cos(a) - d * rx * math.sin(a), ry * math.sin(a) + d * ry * math.cos(a)
            return cx + cp * x - sp * y, cy + sp * x + cp * y
        c1 = point(a1, k)
        c2 = point(a2, -k)
        fin = point(a2)
        sortie.append(("C", *c1, *c2, *fin))
    return sortie


def _chemin(d):
    """Données d'un <path> → liste de commandes absolues M, L, C, Z."""
    jetons = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?", d)
    i, cmd, x, y, x0, y0, sortie, dernier_c = 0, None, 0.0, 0.0, 0.0, 0.0, [], None

    def nombre():
        nonlocal i
        i += 1
        return float(jetons[i - 1])
    while i < len(jetons):
        if re.fullmatch(r"[A-Za-z]", jetons[i]):
            cmd = jetons[i]
            i += 1
            if cmd in "Zz":
                sortie.append(("Z",))
                x, y = x0, y0
                continue
        rel = cmd.islower()
        c = cmd.upper()
        if c == "M":
            nx, ny = nombre(), nombre()
            x, y = (x + nx, y + ny) if rel else (nx, ny)
            x0, y0 = x, y
            sortie.append(("M", x, y))
            cmd = "l" if rel else "L"
        elif c == "L":
            nx, ny = nombre(), nombre()
            x, y = (x + nx, y + ny) if rel else (nx, ny)
            sortie.append(("L", x, y))
        elif c == "H":
            n = nombre()
            x = x + n if rel else n
            sortie.append(("L", x, y))
        elif c == "V":
            n = nombre()
            y = y + n if rel else n
            sortie.append(("L", x, y))
        elif c in "CS":
            if c == "C":
                v = [nombre() for _ in range(6)]
                if rel:
                    v = [v[k] + (x if k % 2 == 0 else y) for k in range(6)]
            else:
                v2 = [nombre() for _ in range(4)]
                if rel:
                    v2 = [v2[k] + (x if k % 2 == 0 else y) for k in range(4)]
                c1 = (2 * x - dernier_c[0], 2 * y - dernier_c[1]) if dernier_c else (x, y)
                v = [*c1, *v2]
            sortie.append(("C", *v))
            dernier_c = (v[2], v[3])
            x, y = v[4], v[5]
            continue
        elif c in "QT":
            if c == "Q":
                q = [nombre() for _ in range(4)]
                if rel:
                    q = [q[k] + (x if k % 2 == 0 else y) for k in range(4)]
            else:
                q2 = [nombre(), nombre()]
                if rel:
                    q2 = [q2[0] + x, q2[1] + y]
                q = [x, y, *q2]
            sortie.append(("C", x + 2 / 3 * (q[0] - x), y + 2 / 3 * (q[1] - y), q[2] + 2 / 3 * (q[0] - q[2]), q[3] + 2 / 3 * (q[1] - q[3]),
                           q[2], q[3]))
            x, y = q[2], q[3]
        elif c == "A":
            rx, ry, phi, grand, sens, nx, ny = (nombre() for _ in range(7))
            if rel:
                nx, ny = x + nx, y + ny
            sortie += _arc_en_courbes(x, y, rx, ry, phi, int(grand), int(sens), nx, ny)
            x, y = nx, ny
        dernier_c = None
    return sortie


def _ellipse(cx, cy, rx, ry):
    k = 0.5523
    return [("M", cx + rx, cy), ("C", cx + rx, cy + k * ry, cx + k * rx, cy + ry, cx, cy + ry),
            ("C", cx - k * rx, cy + ry, cx - rx, cy + k * ry, cx - rx, cy), ("C", cx - rx, cy - k * ry, cx - k * rx, cy - ry, cx, cy - ry),
            ("C", cx + k * rx, cy - ry, cx + rx, cy - k * ry, cx + rx, cy), ("Z",)]


def traces(nom):
    """Icône → liste de commandes absolues dans le repère 24 x 24."""
    racine = ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{corps(nom)}</svg>')
    sortie = []
    for el in racine.iter():
        tag, a = el.tag.split("}")[-1], el.attrib
        f = lambda k, d=0: float(a.get(k, d))
        if tag == "path":
            sortie += _chemin(a["d"])
        elif tag == "circle":
            sortie += _ellipse(f("cx"), f("cy"), f("r"), f("r"))
        elif tag == "ellipse":
            sortie += _ellipse(f("cx"), f("cy"), f("rx"), f("ry"))
        elif tag == "line":
            sortie += [("M", f("x1"), f("y1")), ("L", f("x2"), f("y2"))]
        elif tag in ("polyline", "polygon"):
            p = [float(v) for v in re.findall(r"-?\d*\.?\d+", a["points"])]
            sortie += [("M", p[0], p[1])] + [("L", p[k], p[k + 1]) for k in range(2, len(p), 2)] + ([("Z",)] if tag == "polygon" else [])
        elif tag == "rect":
            x, y, l, h, r = f("x"), f("y"), f("width"), f("height"), f("rx", f("ry"))
            if r:
                d = (f"M{x + r} {y}H{x + l - r}A{r} {r} 0 0 1 {x + l} {y + r}V{y + h - r}A{r} {r} 0 0 1 {x + l - r} {y + h}"
                     f"H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")
                sortie += _chemin(d)
            else:
                sortie += [("M", x, y), ("L", x + l, y), ("L", x + l, y + h), ("L", x, y + h), ("Z",)]
    return sortie


def svg(nom):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{corps(nom)}</svg>'
