"""Chartes des maquettes : tokens de boilerplates-ui (packages/tokens/generated/tokens.json) surchargés par site.
Chaque charte devient un jeu de tokens « charte/<clé> » et un thème « Charte/<clé> » dans Penpot."""
import functools
import json
import os

UI = os.environ.get("BOILERPLATES_UI", os.path.expanduser("~/Applications/boilerplates-ui"))
TOKENS = os.path.join(UI, "packages/tokens/generated/tokens.json")


def _rvb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def _hex(r):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in r)


def melange(a, b, part_b):
    return _hex([x * (1 - part_b) + y * part_b for x, y in zip(_rvb(a), _rvb(b))])


def luminance(h):
    c = [v / 255 for v in _rvb(h)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def sur(fond):
    """Texte lisible sur `fond` : blanc ou quasi-noir, celui qui contraste le plus."""
    return max(("#ffffff", "#111827"), key=lambda t: contraste(fond, t))


def declinaisons(primaire, secondaire, sombre=False):
    base = "#141414" if sombre else "#ffffff"
    return {"color.primary": primaire, "color.primary-dark": melange(primaire, "#000000", 0.25), "color.on-primary": sur(primaire),
            "color.primary-surface-subtle": melange(base, primaire, 0.08), "color.primary-surface": melange(base, primaire, 0.18),
            "color.primary-surface-strong": melange(base, primaire, 0.32), "color.secondary": secondaire}


SOMBRE = {"color.text": "#ffffff", "color.text-muted": "#a3a3a3", "color.surface": "#141414", "color.surface-muted": "#1f1f1f",
          "color.border": "#737373", "color.border-subtle": "#2a2a2a"}

CHARTES = {
    "defaut": {},
    "rrc": declinaisons("#0B1F3A", "#F2B705"),
    "circuit-center": {**declinaisons("#E10600", "#0E0E10"), **SOMBRE, "color.surface": "#0E0E10", "color.surface-muted": "#1a1a1d"},
    "oraki": {**declinaisons("#FF5A1F", "#ffffff", sombre=True), **SOMBRE, "color.surface": "#0A0A0A"},
    "batagora": declinaisons("#4B2BD6", "#2EE6A6"),
    "repamoto": declinaisons("#F25C05", "#1E1E1E"),
    "phl": declinaisons("#1A3DB8", "#C6F432"),
    "mid": declinaisons("#0F6E4F", "#F3E9D2"),
    "portfolio": declinaisons("#0A7480", "#FF6B5B"),
    "cosidam": declinaisons("#0E5E6F", "#FF8A3D"),
    "radio-tuira": declinaisons("#B8461B", "#1C1917"),
    "quai-des-jantes": declinaisons("#1F2937", "#E11D48"),
    "jantes-gommes": declinaisons("#0F172A", "#FACC15"),
    "wering": declinaisons("#A23B72", "#FBEFF3"),
}


@functools.cache
def base():
    """Tokens de boilerplates-ui aplatis : {"color.primary": "#1d4ed8", "space.4": "16px", ...}."""
    def aplatir(d, prefixe=""):
        for k, v in d.items():
            if isinstance(v, dict):
                yield from aplatir(v, f"{prefixe}{k}.")
            else:
                yield f"{prefixe}{k}", v
    return dict(aplatir(json.load(open(TOKENS))["tokens"]))


def valeurs(charte):
    """Valeurs résolues d'une charte (base + surcharges)."""
    return {**base(), **CHARTES[charte]}


def px(v):
    return float(str(v).removesuffix("px"))
