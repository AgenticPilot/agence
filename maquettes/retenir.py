#!/usr/bin/env python3
# retenir.py SITE "requête" INDEX NOM : télécharge le candidat en 1600 px max, sans métadonnées, dans images/SITE/NOM.jpg + crédit
import io, json, os, sys, urllib.request
from PIL import Image, ImageOps
from chercher_images import AGENT, taille

site, requete, index, nom = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
r = json.load(open(f"candidats/{site}/{requete.replace(' ', '-')}.json"))[index]
brut = urllib.request.urlopen(urllib.request.Request(taille(r["url"], 1920), headers=AGENT), timeout=60).read()
im = ImageOps.exif_transpose(Image.open(io.BytesIO(brut))).convert("RGB")
im.thumbnail((1600, 1600))
os.makedirs(f"images/{site}", exist_ok=True)
im.save(f"images/{site}/{nom}.jpg", quality=82, optimize=True)
chemin = f"images/{site}/credits.json"
credits = json.load(open(chemin)) if os.path.exists(chemin) else {}
credits[f"{nom}.jpg"] = {"auteur": r.get("creator"), "licence": f"{r['license']} {r.get('license_version') or ''}".strip(),
                         "source": r.get("foreign_landing_url"), "titre": r.get("title")}
json.dump(credits, open(chemin, "w"), ensure_ascii=False, indent=1)
print(f"images/{site}/{nom}.jpg", im.size, credits[f"{nom}.jpg"]["licence"])
