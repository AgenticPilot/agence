#!/usr/bin/env python3
# generer.py SITE [--penpot] : aperçu HTML + captures dans rendus/SITE/ ; avec --penpot, pousse le fichier
# dans Penpot (équipe agence, projet « Sites clients ») et capture le rendu réel de chaque écran.
import importlib
import os
import subprocess
import sys

import charte_graphique
import icones
from maquette import ICI, apercu, mesurer, penpot, rpc

PLAYWRIGHT = os.environ.get("PLAYWRIGHT", os.path.join(ICI, "node_modules", "playwright"))


def capturer(url, sortie, largeur, hauteur):
    subprocess.run(["node", os.path.join(ICI, "capture.cjs"), url, sortie, str(largeur), str(min(hauteur, 1200)), "3000"],
                   check=True, env={**os.environ, "PLAYWRIGHT": PLAYWRIGHT})


def construire():
    p = module.pages()
    return p + [charte_graphique.page(module.NOM, p, getattr(module, "CHARTE", "defaut"))]


site = sys.argv[1]
module = importlib.import_module(f"sites.{site}")
pages = construire()
for _ in range(3):  # textes pas encore mesurés : mesure exacte puis recalcul (les hauteurs déplacent la suite de la page)
    if not mesurer():
        break
    pages = construire()
dossier = os.path.join(ICI, "rendus", site)
os.makedirs(dossier, exist_ok=True)

if "--penpot" in sys.argv and not getattr(module, "PENPOT", True):
    sys.exit(f"{module.NOM} : pas de Penpot pour ce site (voir PENPOT dans sites/{site}.py), aperçu HTML seulement")
if "--penpot" in sys.argv:
    adresse = penpot(module.NOM, pages, getattr(module, "CHARTE", "defaut"), getattr(module, "MINIATURE", None))
    print(adresse)
    fid = adresse.split("file-id=")[1].split("&")[0]
    donnees = rpc("get-file", {"id": fid})["data"]
    for id_page in donnees["pages"]:
        p = donnees["pagesIndex"][id_page]
        for o in p["objects"].values():
            if o["type"] == "frame" and o["parentId"] == "00000000-0000-0000-0000-000000000000" and o["id"] != o["parentId"]:
                sortie = os.path.join(dossier, f"penpot-{p['name']}-{o['name']}.png".replace(" ", "_"))
                capturer(f"http://127.0.0.1:9001/render.html?file-id={fid}&page-id={id_page}&object-id={o['id']}&route=objects",
                         sortie, int(o["width"]), int(o["height"]))
                print(sortie)
else:
    for chemin, largeur, hauteur in apercu(pages, dossier, getattr(module, "CHARTE", "defaut")):
        sortie = chemin.replace(".html", ".png")
        capturer(f"file://{chemin}", sortie, largeur, hauteur)
        print(sortie)

if icones.MANQUANTES:
    print("Icônes absentes du sprite de boilerplates-ui (à ajouter à packages/css/icons/icons.json) :", ", ".join(sorted(icones.MANQUANTES)))
