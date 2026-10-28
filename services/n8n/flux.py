#!/usr/bin/env python3
"""Workflows de l'agence dans n8n, relançable : un identifiant ou un workflow qui existe déjà (même nom) est laissé tel quel.

- identifiants (en-tête Authorization) : Teable, Mattermost (jetons d'Humain, ~/.config/<outil>/jeton), Laya (API_KEY)
- workflows : services/n8n/flux/*.json, importés INACTIFS (les activer dans n8n après relecture), avec les identifiants
  de cette installation à la place des gabarits __ORGA__ (organisation Paperclip), __TABLE__ (table Tickets de Teable),
  __CANAL__ (Town Square de l'équipe agence), __MACHINE__, __MODELE__ (modèle Ollama de la rédaction) et __CRED_*__

Usage : python3 services/n8n/flux.py [--remplacer] [modèle Ollama, ministral-3:8b sinon]
        --remplacer : réécrit les workflows déjà présents depuis leur fichier (nœuds, liaisons et réglages)
"""
import http.cookiejar
import json
import sys
import urllib.request
from pathlib import Path

N8N = "http://127.0.0.1:5678/rest"
MAISON = Path.home()
ICI = Path(__file__).resolve().parent
REMPLACER = "--remplacer" in sys.argv
ARGS = [a for a in sys.argv[1:] if a != "--remplacer"]
MODELE = ARGS[0] if ARGS else "ministral-3:8b"


def lire_env(chemin):
    return dict(l.split("=", 1) for l in Path(chemin).read_text().splitlines() if "=" in l and not l.startswith("#"))


def jeton(outil):
    return (MAISON / f".config/{outil}/jeton").read_text().strip()


cookies = http.cookiejar.CookieJar()
web = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))


def appel(methode, url, corps=None, entetes=None):
    req = urllib.request.Request(url, data=json.dumps(corps).encode() if corps is not None else None, method=methode,
                                 headers={"Content-Type": "application/json", **(entetes or {})})
    with web.open(req, timeout=60) as r:
        texte = r.read()
        return json.loads(texte) if texte else None


def teable(chemin):
    return appel("GET", "http://127.0.0.1:8040/api" + chemin, entetes={"Authorization": f"Bearer {jeton('teable')}"})


def par_nom(liste, nom):
    return next(x["id"] for x in liste if x["name"] == nom)


# Identifiants de cette installation
commun = lire_env(MAISON / "services/agence.env")
orga = par_nom(appel("GET", "http://127.0.0.1:3101/api/companies"), "Agence")
espace = par_nom(teable("/space"), "Agence")
table = par_nom(teable(f"/base/{par_nom(teable(f'/space/{espace}/base'), 'Production')}/table"), "Tickets")
canal = appel("GET", "http://127.0.0.1:8065/api/v4/teams/name/agence/channels/name/town-square",
              entetes={"Authorization": f"Bearer {jeton('mattermost')}"})["id"]

appel("POST", N8N + "/login", {"emailOrLdapLoginId": commun["COURRIEL"], "password": lire_env(MAISON / "services/n8n/secrets.env")["ADMIN_PASSWORD"]})

CREDENTIALS = {
    "__CRED_TEABLE__": ("Teable de l'agence", f"Bearer {jeton('teable')}"),
    "__CRED_MATTERMOST__": ("Mattermost de l'agence", f"Bearer {jeton('mattermost')}"),
    "__CRED_LAYA__": ("Laya de l'agence", f"Bearer {lire_env(MAISON / 'services/laya/secrets.env')['API_KEY']}"),
}
existants = {c["name"]: c["id"] for c in appel("GET", N8N + "/credentials")["data"]}
gabarits = {"__ORGA__": orga, "__TABLE__": table, "__CANAL__": canal, "__MACHINE__": commun["NOM"], "__MODELE__": MODELE}
for cle, (nom, valeur) in CREDENTIALS.items():
    if nom not in existants:
        existants[nom] = appel("POST", N8N + "/credentials", {"name": nom, "type": "httpHeaderAuth", "data": {"name": "Authorization", "value": valeur}})["data"]["id"]
        print(f"identifiant créé : {nom}")
    gabarits[cle] = existants[nom]

flux = {w["name"]: w["id"] for w in appel("GET", N8N + "/workflows")["data"]}
for f in sorted((ICI / "flux").glob("*.json")):
    texte = f.read_text()
    for cle, valeur in gabarits.items():
        texte = texte.replace(cle, valeur)
    w = json.loads(texte)
    if w["name"] in flux:
        if REMPLACER:
            actuel = appel("GET", f"{N8N}/workflows/{flux[w['name']]}")["data"]
            appel("PATCH", f"{N8N}/workflows/{actuel['id']}", {**w, "versionId": actuel["versionId"]})
            print(f"remplacé : {w['name']}")
        else:
            print(f"déjà présent : {w['name']}")
        continue
    appel("POST", N8N + "/workflows", {**w, "active": False})
    print(f"importé (inactif) : {w['name']}")
