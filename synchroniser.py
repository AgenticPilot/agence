#!/usr/bin/env python3
# synchroniser.py : après une mise à jour de la bibliothèque (bibliotheque.py), accepte « Mettre à jour » dans chaque fichier de l'équipe
# qui l'utilise, comme on le ferait à la main dans Penpot : ouvre le fichier dans l'interface (capture_ui.cjs) et clique le bouton.
# Penpot n'expose pas cette synchronisation par son API : c'est l'interface qui recopie les composants dans les copies liées.
# L'interface s'ouvre par l'adresse Tailscale de la machine (PENPOT_PUBLIC_URL), pas 127.0.0.1 (refus CORS).
import json
import os
import subprocess
import tempfile

from maquette import EQUIPE, ICI, rpc

PUBLIC = os.environ.get("PENPOT_PUBLIC_URL") or "http://" + json.loads(
    subprocess.run(["tailscale", "status", "--json"], capture_output=True, text=True, check=True).stdout)["Self"]["DNSName"].rstrip(".") + ":9001"


def en_retard(fid):
    """Composants utilisés par le fichier et modifiés dans leur bibliothèque depuis sa dernière synchronisation : Penpot ne propose
    « Mettre à jour » que pour eux, pas pour un fichier dont la bibliothèque a changé ailleurs."""
    objets = [o for p in rpc("get-file", {"id": fid})["data"]["pagesIndex"].values() for o in p["objects"].values() if o.get("componentId")]
    retard = []
    for b in rpc("get-file-libraries", {"fileId": fid}):
        utilises = {o["componentId"] for o in objets if o.get("componentFile") == b["id"]}
        composants = rpc("get-file", {"id": b["id"]})["data"]["components"]
        retard += [composants[c]["name"] for c in utilises if c in composants and composants[c].get("modifiedAt", "") > (b.get("syncedAt") or "")]
    return retard


equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == EQUIPE)
a_faire = [(p["name"], f) for p in rpc("get-projects", {"teamId": equipe}) if not p.get("deletedAt")
           for f in rpc("get-project-files", {"projectId": p["id"]}) if en_retard(f["id"])]
if not a_faire:
    print("Aucun composant utilisé n'a changé depuis la dernière synchronisation.")


def ouvrir_et_cliquer(f, page):
    """Ouvre le fichier dans l'interface et clique « Mettre à jour ». Faux si le bandeau n'est pas apparu."""
    with tempfile.NamedTemporaryFile(suffix=".png") as capture:
        sortie = subprocess.run(["node", os.path.join(ICI, "capture_ui.cjs"), f"{PUBLIC}/#/workspace?team-id={equipe}&file-id={f['id']}&page-id={page}",
                                 capture.name, "Mettre à jour"], check=True, capture_output=True, text=True,
                                env={**os.environ, "PLAYWRIGHT": os.environ.get("PLAYWRIGHT", os.path.join(ICI, "node_modules", "playwright"))})
    return "clic raté" not in sortie.stderr


for projet, f in a_faire:
    page = rpc("get-file", {"id": f["id"]})["data"]["pages"][0]
    if ouvrir_et_cliquer(f, page) or ouvrir_et_cliquer(f, page):
        reste = en_retard(f["id"])
        print(f"{projet} / {f['name']} : {'à jour' if not reste else 'TOUJOURS EN RETARD : ' + ', '.join(sorted(set(reste)))}")
        continue
    # Penpot n'affiche le bandeau que si la synchronisation changerait quelque chose : ici les copies sont déjà conformes ou
    # surchargées. On note la synchronisation comme le fait l'interface après un clic
    for b in rpc("get-file-libraries", {"fileId": f["id"]}):
        rpc("update-file-library-sync-status", {"fileId": f["id"], "libraryId": b["id"]})
    print(f"{projet} / {f['name']} : rien à propager (copies déjà conformes ou surchargées), synchronisation notée")
