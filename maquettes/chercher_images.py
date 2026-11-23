#!/usr/bin/env python3
# chercher_images.py SITE "requête" [N] : planche de candidats libres (Openverse) dans candidats/SITE/<requête>.jpg
# SOURCE=stocksnap par défaut (CC0), SOURCE=wikimedia ou flickr possibles.
import json, os, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw

AGENT = {"User-Agent": "maquettes-sites/1.0 (https://github.com/kewinMarchand)"}


def taille(url, largeur):
    """Wikimedia refuse les originaux en rafale (429) : passer par une vignette à la largeur demandée."""
    if "upload.wikimedia.org/wikipedia/commons/" not in url or "/thumb/" in url:
        return url
    debut, fin = url.split("/commons/", 1)
    nom = fin.rsplit("/", 1)[1]
    return f"{debut}/commons/thumb/{fin}/{largeur}px-{nom}" + (".jpg" if nom.lower().endswith((".tif", ".tiff")) else "")


def chercher(site, requete, n):
    dossier = f"candidats/{site}"
    os.makedirs(dossier, exist_ok=True)
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
        {"q": requete, "license": "cc0,pdm,by,by-sa", "source": os.environ.get("SOURCE", "stocksnap"), "aspect_ratio": "wide",
         "size": "large", "page_size": n, "mature": "false"})
    resultats = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=AGENT)))["results"]
    vignettes = []
    for i, r in enumerate(resultats):
        try:
            time.sleep(1)
            req = urllib.request.Request(taille(r["url"], 330), headers=AGENT)
            chemin = f"{dossier}/.v{i}"
            open(chemin, "wb").write(urllib.request.urlopen(req, timeout=30).read())
            im = Image.open(chemin).convert("RGB")
            im.thumbnail((316, 180))
            vignettes.append((i, im))
            os.remove(chemin)
        except Exception:
            pass
    planche = Image.new("RGB", (4 * 320, max(1, (len(vignettes) + 3) // 4) * 200), "white")
    for k, (i, im) in enumerate(vignettes):
        planche.paste(im, ((k % 4) * 320, (k // 4) * 200))
        ImageDraw.Draw(planche).text(((k % 4) * 320 + 4, (k // 4) * 200 + 182), f"{i}", fill="black")
    nom = requete.replace(" ", "-")
    planche.save(f"{dossier}/{nom}.jpg", quality=80)
    json.dump(resultats, open(f"{dossier}/{nom}.json", "w"), ensure_ascii=False, indent=1)
    print(f"{dossier}/{nom}.jpg", len(vignettes))


if __name__ == "__main__":
    chercher(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12)
