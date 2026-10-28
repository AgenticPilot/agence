#!/usr/bin/env python3
"""Contenu d'Onyx, relançable : ce qui existe déjà (même nom) est laissé tel quel.

- fournisseur LLM « Ollama » (modèles locaux, par le relais passerelle-ollama) et modèle par défaut
- sources indexées : textes officiels, fiches de révision, documentation de l'agence (Markdown seulement), une par ensemble de documents
- agents : Référent accessibilité, Guide de l'agence, Coach de révision

Usage : python3 services/onyx/contenu.py [modèle par défaut, ministral-3:8b sinon]
Compte : COURRIEL de ~/services/agence.env (.local remplacé par .example.com), mot de passe ADMIN_PASSWORD de ~/services/onyx/secrets.env.
"""
import http.cookiejar
import io
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile
from pathlib import Path

API = "http://127.0.0.1:8050/api"
OLLAMA = "http://10.204.0.1:11434"   # passerelle du réseau d'Onyx, voir compose.yaml
MODELE = sys.argv[1] if len(sys.argv) > 1 else "ministral-3:8b"
MAISON = Path.home()
AGENCE = Path(__file__).resolve().parents[2]

# Sources : nom (aussi celui de l'ensemble de documents), description, dossier, motifs. Pas de dossier client, ni carriere ni coffres.
SOURCES = [
    ("Référentiels officiels", "Textes officiels qui font foi : RGAA, WCAG, WAI-ARIA, OWASP ASVS, RGESN, Opquast, RGPD (CNIL), PSR, Core Web Vitals",
     MAISON / "Documents/dev/referentiels", ["**/*.md"]),
    ("Fiches de révision", "Une fiche par notion (accessibilité, sécurité, TypeScript, DDD, écoconception…), chacune avec sa source",
     MAISON / "Documents/dev/revisions", ["**/*.md"]),
    ("Agence", "Fonctionnement de l'agence : services, commandes des agents, organisation Paperclip, skills et règles",
     AGENCE, ["README.md", "docs/**/*.md", "services/*/README.md", "services/paperclip/skills/**/*.md", "services/paperclip/regles/**/*.md"]),
]

AGENTS = [
    {
        "name": "Référent accessibilité",
        "description": "Répond sur l'accessibilité en citant le critère RGAA ou WCAG numéroté et le texte officiel.",
        "sources": ["Référentiels officiels", "Fiches de révision"],
        "system_prompt": (
            "Tu es le référent accessibilité de l'agence. Tu réponds en français, court et concret. Chaque règle citée porte son numéro "
            "(critère RGAA 4.1.2, critère de succès WCAG 2.1 et niveau) et vient des documents trouvés par la recherche : les Référentiels "
            "officiels font foi, les fiches de révision expliquent. Si les documents ne permettent pas de trancher, dis-le au lieu d'inventer. "
            "Pour du code, donne le correctif HTML ou ARIA minimal."
        ),
        "starters": [
            ("Formulaire", "Quels critères RGAA s'appliquent à un formulaire de contact, avec le correctif pour chacun ?"),
            ("Contraste", "Quel contraste minimum pour le texte d'un bouton, et quel critère le fixe ?"),
            ("RGAA et WCAG", "Qu'ajoute le RGAA 4.1.2 aux WCAG 2.1 niveau AA ?"),
        ],
    },
    {
        "name": "Guide de l'agence",
        "description": "Explique comment fonctionne l'agence : outils, commandes des agents, chaîne de traitement d'un ticket.",
        "sources": ["Agence"],
        "system_prompt": (
            "Tu es le guide de l'agence. Tu expliques en français comment elle fonctionne : ses services, les commandes des agents, "
            "l'organisation Paperclip et la chaîne d'un ticket. Tu t'appuies seulement sur la documentation trouvée par la recherche "
            "et tu cites le fichier (chemin) d'où vient chaque réponse. Une commande se donne telle quelle, prête à copier."
        ),
        "starters": [
            ("Nouveau client", "Comment créer un nouveau client dans tous les outils ?"),
            ("Ticket vers agent", "Comment un ticket Teable devient-il une tâche pour un agent ?"),
            ("Temps et facture", "Comment le temps des agents devient-il une facture ?"),
        ],
    },
    {
        "name": "Coach de révision",
        "description": "Fait réviser par QCM corrigés, à partir des fiches de révision et des textes officiels.",
        "sources": ["Fiches de révision", "Référentiels officiels"],
        "system_prompt": (
            "Tu es un coach de révision. Sur le thème demandé, tu poses un QCM de 5 questions (4 choix, une seule bonne réponse), "
            "construit à partir des fiches de révision trouvées. Tu attends les réponses, puis tu corriges chaque question en citant la "
            "fiche et, quand elle existe, la règle officielle numérotée. Tu termines par les notions à revoir. En français."
        ),
        "starters": [
            ("Images RGAA", "QCM sur les images et le RGAA"),
            ("TypeScript", "QCM sur le typage strict en TypeScript"),
            ("Sécurité web", "QCM sur l'OWASP ASVS et les failles courantes"),
        ],
    },
]


def lire_env(chemin):
    return dict(l.split("=", 1) for l in Path(chemin).read_text().splitlines() if "=" in l and not l.startswith("#"))


cookies = http.cookiejar.CookieJar()
web = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))


def appel(methode, chemin, corps=None, type_corps="application/json"):
    donnees = corps if isinstance(corps, (bytes, type(None))) else json.dumps(corps).encode()
    req = urllib.request.Request(API + chemin, data=donnees, method=methode, headers={"Content-Type": type_corps} if donnees else {})
    try:
        with web.open(req, timeout=600) as r:
            texte = r.read()
            return json.loads(texte) if texte else None
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{methode} {chemin} : {e.code} {e.read()[:300].decode(errors='replace')}")


def connexion():
    courriel = lire_env(MAISON / "services/agence.env")["COURRIEL"]
    if courriel.endswith(".local"):
        courriel = courriel[: -len(".local")] + ".example.com"
    mdp = lire_env(MAISON / "services/onyx/secrets.env")["ADMIN_PASSWORD"]
    corps = urllib.parse.urlencode({"username": courriel, "password": mdp}).encode()
    appel("POST", "/auth/login", corps, "application/x-www-form-urlencoded")


def fournisseur():
    if any(p["name"] == "Ollama" for p in appel("GET", "/admin/llm/provider")["providers"]):
        return print("Ollama : déjà configuré")
    try:
        modeles = appel("POST", "/admin/llm/ollama/available-models", {"api_base": OLLAMA})
    except SystemExit as e:
        return print(f"Ollama injoignable depuis Onyx (pare-feu ? voir services/onyx/apres.sh) : {e}")
    configs = [{"name": m["name"], "is_visible": True, "display_name": m["display_name"], "max_input_tokens": m["max_input_tokens"],
                "supports_image_input": m["supports_image_input"]} for m in modeles if not m["name"].endswith(":cloud")]
    vue = appel("PUT", "/admin/llm/provider?is_creation=true",
                {"name": "Ollama", "provider": "ollama_chat", "api_base": OLLAMA, "is_public": True, "model_configurations": configs})
    noms = [c["name"] for c in configs]
    choisi = MODELE if MODELE in noms else noms[0]
    appel("POST", "/admin/llm/default", {"provider_id": vue["id"], "model_name": choisi})
    print(f"Ollama : {len(noms)} modèles, par défaut {choisi}")


def zip_source(dossier, motifs):
    fichiers = sorted({f for m in motifs for f in dossier.glob(m) if f.is_file() and ".git" not in f.parts})
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for f in fichiers:
            z.write(f, f.relative_to(dossier))
    return tampon.getvalue(), len(fichiers)


def envoyer(nom_fichier, contenu):
    limite = uuid.uuid4().hex
    corps = (f"--{limite}\r\nContent-Disposition: form-data; name=\"files\"; filename=\"{nom_fichier}\"\r\n"
             "Content-Type: application/zip\r\n\r\n").encode() + contenu + f"\r\n--{limite}--\r\n".encode()
    return appel("POST", "/manage/admin/connector/file/upload?unzip=true", corps, f"multipart/form-data; boundary={limite}")


def sources():
    existants = {c["name"] for c in appel("GET", "/manage/admin/connector") or []}
    ensembles = {e["name"]: e["id"] for e in appel("GET", "/manage/document-set") or []}
    for nom, description, dossier, motifs in SOURCES:
        if nom in ensembles:
            print(f"{nom} : déjà indexé")
            continue
        if not dossier.is_dir():
            print(f"{nom} : {dossier} absent, ignoré")
            continue
        if nom in existants:
            print(f"{nom} : connecteur présent sans ensemble de documents, à vérifier dans l'interface")
            continue
        contenu, n = zip_source(dossier, motifs)
        envoi = envoyer(f"{nom}.zip", contenu)
        reponse = appel("POST", "/manage/admin/connector-with-mock-credential", {
            "name": nom, "source": "file", "input_type": "load_state", "access_type": "public", "refresh_freq": None, "prune_freq": None,
            "connector_specific_config": {"file_locations": envoi["file_paths"], "file_names": envoi["file_names"],
                                          "zip_metadata_file_id": envoi["zip_metadata_file_id"]}})
        ensembles[nom] = appel("POST", "/manage/admin/document-set",
                               {"name": nom, "description": description, "cc_pair_ids": [reponse["data"]], "is_public": True})
        print(f"{nom} : {n} fichiers envoyés, indexation lancée")
    return ensembles


def agents(ensembles):
    existants = {p["name"] for p in appel("GET", "/persona") or []}
    recherche = [t["id"] for t in appel("GET", "/tool") if t.get("in_code_tool_id") == "SearchTool"]
    for a in AGENTS:
        if a["name"] in existants:
            print(f"{a['name']} : déjà créé")
            continue
        appel("POST", "/persona", {
            "name": a["name"], "description": a["description"], "is_public": True, "tool_ids": recherche,
            "document_set_ids": [ensembles[s] for s in a["sources"] if isinstance(ensembles.get(s), int)],
            "starter_messages": [{"name": n, "message": m} for n, m in a["starters"]],
            "system_prompt": a["system_prompt"], "task_prompt": "", "datetime_aware": False})
        print(f"{a['name']} : créé")


connexion()
fournisseur()
agents(sources())
