#!/usr/bin/env python3
# sauvegarder.py : exporte la bibliothèque et les maquettes du projet « Sites clients » (équipe Penpot agence) au format .penpot,
# images incluses, dans penpot/<fichier>.penpot (versionné : l'historique git date les exports). Réimport : Penpot > Importer,
# la bibliothèque d'abord.
import json
import os
import urllib.request
import zipfile

import maquette
from maquette import ICI, PENPOT, rpc


def exporter(fid, chemin):
    entete = {"Authorization": f"Token {maquette.JETON}", "Content-Type": "application/json"}
    req = urllib.request.Request(f"{PENPOT}/api/rpc/command/export-binfile", method="POST", headers=entete,
                                 data=json.dumps({"fileId": fid, "includeLibraries": False, "embedAssets": True}).encode())
    flux = urllib.request.urlopen(req, timeout=300).read().decode()
    fin = next(e for e in flux.split("\n\n") if e.startswith("event: end"))
    adresse = json.loads(fin.split("data: ", 1)[1])["~#uri"]
    adresse = PENPOT + "/assets/" + adresse.split("/assets/", 1)[1]
    with urllib.request.urlopen(urllib.request.Request(adresse, headers={"Authorization": f"Token {maquette.JETON}"}), timeout=300) as r:
        open(chemin, "wb").write(r.read())
    zipfile.ZipFile(chemin).testzip()


rpc("get-profile", {})
equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == maquette.EQUIPE)
dossier = os.path.join(ICI, "penpot")
os.makedirs(dossier, exist_ok=True)
# La bibliothèque et les maquettes des sites (pas les maquettes de tickets des agents, rangées dans les projets clients)
fichiers = [f for p in rpc("get-projects", {"teamId": equipe}) if not p.get("deletedAt") for f in rpc("get-project-files", {"projectId": p["id"]})
            if p["name"] == maquette.PROJET or (p["name"] == "Bibliothèques" and f["name"] == "Bibliothèque boilerplates-ui")]
for f in sorted(fichiers, key=lambda f: f["name"]):
    chemin = os.path.join(dossier, f"{f['name']}.penpot")
    exporter(f["id"], chemin)
    print(f"{chemin}  {os.path.getsize(chemin) // 1024} Ko")
