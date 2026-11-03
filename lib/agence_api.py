"""Appels d'API des outils d'agence, partagés par les commandes Python de outils/ (donnees-fictives, client).

Jetons : ceux du compte administrateur de chaque outil, créés par outils/jetons dans ~/.config/<outil>/jeton.
Une erreur d'API arrête la commande avec la requête et la réponse.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CONFIG = Path.home() / ".config"
AGENTS = CONFIG / "agents"

# Nom de la machine sur Tailscale et domaine des adresses lisibles (NOM_MACHINE et DOMAINE de machine.conf, puis de
# agence.conf) : les liens des données portent le gabarit {{MACHINE}}, pour que le dépôt reste anonyme
MAISON = os.environ.get("AGENCE_MAISON") or str(Path.home())
MACHINE, DOMAINE = (subprocess.run(["bash", "-c", 'for c in "$1/.config/installation/machine.conf" "$1/.config/agence/agence.conf"; do '
                                    '[ -f "$c" ] && . "$c"; done 2>/dev/null; echo "${NOM_MACHINE:-localhost} ${DOMAINE:-agence.internal}"', "-", MAISON],
                                   capture_output=True, text=True, env={**os.environ, "HOME": MAISON}).stdout.split() + ["localhost", "agence.internal"])[:2]


def adresse(service):
    """Adresse cliquable d'un outil depuis n'importe quel appareil du réseau Tailscale (aiguilleur du dépôt installation)."""
    return f"http://{service}.{DOMAINE}"


def jeton(chemin):
    return chemin.read_text().strip()


def appel(methode, url, entetes, corps=None, brut=False):
    donnees = None
    if corps is not None:
        donnees = corps if isinstance(corps, bytes) else json.dumps(corps).encode()
        entetes = {"Content-Type": "application/json", **entetes}
    requete = urllib.request.Request(url, data=donnees, method=methode, headers=entetes)
    # Un service qui vient de (re)démarrer coupe les connexions : nouvel essai toutes les 2 s, 2 minutes au plus
    for essai in range(60):
        try:
            with urllib.request.urlopen(requete) as reponse:
                contenu = reponse.read()
            break
        except urllib.error.HTTPError as e:
            if e.code in (502, 503) and essai < 59:
                time.sleep(2)
                continue
            sys.exit(f"{methode} {url} : {e.code} {e.read().decode()[:300]}")
        except (urllib.error.URLError, ConnectionError):
            if essai == 59:
                sys.exit(f"{methode} {url} : injoignable")
            time.sleep(2)
    if brut:
        return contenu
    return json.loads(contenu) if contenu.strip() else None


# --- Kimai ---
KU = "http://127.0.0.1:8010/api"
KH = {"Authorization": f"Bearer {jeton(CONFIG / 'kimai/jeton')}"}


def kimai(methode, chemin, corps=None):
    return appel(methode, f"{KU}/{chemin}", KH, corps)


# --- Dolibarr ---
DU = "http://127.0.0.1:8020/api/index.php"
DH = {"DOLAPIKEY": jeton(CONFIG / "dolibarr/jeton"), "Accept": "application/json"}


def dolibarr(methode, chemin, corps=None):
    return appel(methode, f"{DU}/{chemin}", DH, corps)


def dolibarr_liste(chemin):
    try:
        return dolibarr("GET", chemin)
    except SystemExit:   # Dolibarr répond 404 sur une liste vide
        return []


# --- Forgejo ---
FU = "http://127.0.0.1:3030/api/v1"
FJ = jeton(CONFIG / "forgejo/jeton")
FH = {"Authorization": f"token {FJ}"}


def forgejo(methode, chemin, corps=None, sudo=None):
    entetes = {**FH, **({"Sudo": sudo} if sudo else {})}
    return appel(methode, f"{FU}/{chemin}", entetes, corps)


def forgejo_existe(chemin):
    try:
        forgejo("GET", chemin)
        return True
    except SystemExit:
        return False


def principale_de(nom):
    return forgejo("GET", f"repos/{nom}/{nom}")["default_branch"]


# Une organisation par client, au nom du dépôt : accès gérable client par client, un fork de chaque modèle possible par client
def forgejo_organisation(orga, nom_complet):
    if not forgejo_existe(f"orgs/{orga}"):
        forgejo("POST", "orgs", {"username": orga, "full_name": nom_complet, "visibility": "private"})
    equipes = {e["name"]: e["id"] for e in forgejo("GET", f"orgs/{orga}/teams")}
    if "agents" not in equipes:
        equipes["agents"] = forgejo("POST", f"orgs/{orga}/teams", {
            "name": "agents", "permission": "write", "includes_all_repositories": True,
            "units": ["repo.code", "repo.issues", "repo.pulls", "repo.releases", "repo.wiki"]})["id"]
    for a in sorted(p.name for p in AGENTS.iterdir() if (p / "forgejo").is_file()):
        forgejo("PUT", f"teams/{equipes['agents']}/members/{a}")


# --- GlitchTip ---
GU = "http://127.0.0.1:8000/api/0"
GTH = {"Authorization": f"Bearer {jeton(CONFIG / 'glitchtip/jeton')}"}


def glitchtip(methode, chemin, corps=None):
    return appel(methode, f"{GU}/{chemin}", GTH, corps)


# --- Matomo ---
MU = "http://127.0.0.1:8030/index.php"
MJ = jeton(CONFIG / "matomo/jeton")


def matomo(methode, **params):
    corps = urllib.parse.urlencode({"module": "API", "method": methode, "format": "json", "token_auth": MJ, **params}).encode()
    r = appel("POST", MU, {"Content-Type": "application/x-www-form-urlencoded"}, corps)
    if isinstance(r, dict) and r.get("result") == "error":
        sys.exit(f"Matomo {methode} : {r.get('message')}")
    return r


# --- Penpot ---
PU = "http://127.0.0.1:9001/api/rpc/command"
PH = {"Authorization": f"Token {jeton(CONFIG / 'penpot/jeton')}", "Accept": "application/json"}


def penpot(commande, corps=None):
    return appel("POST", f"{PU}/{commande}", PH, corps or {})


# --- Teable ---
TU = "http://127.0.0.1:8040/api"
TH = {"Authorization": f"Bearer {jeton(CONFIG / 'teable/jeton')}"}


def teable(methode, chemin, corps=None):
    return appel(methode, f"{TU}/{chemin}", TH, corps)


# --- Paperclip : un projet par client dans l'organisation « Agence », espace de travail = dépôt Forgejo du client ---
PAPERCLIP = "http://127.0.0.1:" + subprocess.run(
    ["bash", "-c", '. "$1"; echo "$PORT"', "-", str(Path(os.path.realpath(__file__)).parent.parent / "services/paperclip/service.conf")],
    capture_output=True, text=True).stdout.strip() + "/api"


def paperclip_projet(nom, depot):
    orga = next(c["id"] for c in appel("GET", f"{PAPERCLIP}/companies", {}) if c["name"] == "Agence" and c["status"] != "archived")
    projets = {p["name"]: p for p in appel("GET", f"{PAPERCLIP}/companies/{orga}/projects", {})}
    if nom not in projets:
        projets[nom] = appel("POST", f"{PAPERCLIP}/companies/{orga}/projects", {}, {
            "name": nom, "description": f"Production du client {nom}. Dépôt : {depot}",
            "workspace": {"name": nom, "sourceType": "git_repo", "repoUrl": f"{depot}.git", "isPrimary": True}})
    return f"{adresse('paperclip')}/AGE/projects/{projets[nom]['urlKey']}"
