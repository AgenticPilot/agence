#!/usr/bin/env python3
# bibliotheque.py [--forcer] : met à jour dans Penpot le fichier partagé « Bibliothèque boilerplates-ui » (équipe agence, projet
# « Bibliothèques ») : tokens de boilerplates-ui + une charte par site (thèmes « Charte/<site> »), composants dessinés d'après son CSS,
# icônes du sprite et celles utilisées par les maquettes hors sprite. Créé s'il manque, sinon modifié EN PLACE (même fichier, mêmes
# identifiants) : les maquettes gardent leurs copies liées et Penpot leur propose « Mettre à jour » (synchroniser.py l'accepte pour elles).
# Seuls les composants changés dans le code sont réécrits ; un composant retouché à la main dans Penpot depuis le dernier passage n'est
# pas écrasé (conflit signalé ; --forcer le remet d'après le code). État du dernier passage : penpot/bibliotheque-etat.json.
import base64
import hashlib
import json
import os
import struct
import sys
import uuid

import bibli
import chartes
import icones
from maquette import EQUIPE, ICI, PENPOT, RACINE, geo, mesurer, rpc, transit

NOM = "Bibliothèque boilerplates-ui"
PROJET = "Bibliothèques"
ETAT = os.path.join(ICI, "penpot", "bibliotheque-etat.json")
# Attributs propres à la position dans l'arbre : ils ne disent rien d'une retouche
HORS_SIGNATURE = {"id", "parentId", "frameId", "componentFile", "shapes", "positionData"}
# Attributs d'une racine de composant qu'on ne réécrit pas : les modifier détacherait ou supprimerait le composant
FIXES_RACINE = HORS_SIGNATURE | {"type", "componentId", "componentRoot", "mainInstance"}
# Valeurs énumérées : des mots-clés en transit, pas des chaînes
MOTS_CLES = {"strokeStyle", "strokeAlignment", "strokeCapStart", "strokeCapEnd", "growType", "blendMode"}


def titre(nom, x, y):
    i = str(uuid.uuid5(bibli.ESPACE, f"titre:{nom}"))
    feuille = {"text": nom, "fontId": bibli.POLICE, "fontFamily": bibli.POLICE, "fontVariantId": "bold", "fontSize": "24",
               "fontWeight": "700", "fontStyle": "normal", "fills": [{"fillColor": "#111827", "fillOpacity": 1}]}
    return {"id": i, "type": "text", "name": nom, **geo(x, y, 900, 24 * 1.3), "parentId": RACINE, "frameId": RACINE, "growType": "fixed",
            "fills": [], "strokes": [], "content": {"type": "root", "children": [{"type": "paragraph-set", "children": [
                {"type": "paragraph", "children": [feuille], **{k: v for k, v in feuille.items() if k != "text"}}]}]}}


def generer(fid):
    """Ce que le code dessine : {groupe: (page, [objets])} (un groupe par composant, plus « titres ») et les composants."""
    v = chartes.valeurs("defaut")
    groupes, par_famille = {"titres": ("Composants", [])}, {}
    for nom in bibli.CATALOGUE:
        par_famille.setdefault(nom.split("/")[0], []).append(nom)
    y = 0
    for famille, noms in par_famille.items():
        if famille.startswith("Icône"):
            y_icone = 0 if famille == "Icône" else 200
            groupes.setdefault("titres Icônes", ("Icônes", []))[1].append(titre(famille, 0, y_icone))
            for k, nom in enumerate(noms):
                groupes[nom] = ("Icônes", bibli.principal(nom, (k % 12) * 64, y_icone + 80 + (k // 12) * 64, fid, v))
            continue
        groupes["titres"][1].append(titre(famille, 0, y))
        x, h_rangee = 0, 0
        for nom in noms:
            l, h = bibli.taille(nom)
            groupes[nom] = ("Composants", bibli.principal(nom, x, y + 80, fid, v))
            x += max(l, 160) + 40
            h_rangee = max(h_rangee, h)
        y += 80 + h_rangee + 100
    composants = {nom: {"id": bibli.id_composant(nom), "name": nom.rsplit("/", 1)[1], "path": nom.rsplit("/", 1)[0],
                        "mainInstanceId": groupes[nom][1][0]["id"], "page": groupes[nom][0]} for nom in bibli.CATALOGUE}
    return groupes, composants


def normal(v):
    if isinstance(v, float):
        return round(v, 2)
    if isinstance(v, dict):
        return {k: normal(x) for k, x in v.items()}
    if isinstance(v, list):
        return [normal(x) for x in v]
    return v


def signature(obj, cles):
    return hashlib.sha1(json.dumps(normal({k: obj.get(k) for k in cles}), sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def envoyer(fid, changes):
    for k in range(0, len(changes), 400):
        f = rpc("get-file", {"id": fid})
        rpc("update-file", {"id": fid, "sessionId": str(uuid.uuid4()), "revn": f["revn"], "vern": f.get("vern", 0), "changes": changes[k:k + 400]})


def projet_bibliotheques():
    equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == EQUIPE)
    projet = next((p["id"] for p in rpc("get-projects", {"teamId": equipe}) if p["name"] == PROJET and not p.get("deletedAt")), None)
    return equipe, projet or rpc("create-project", {"teamId": equipe, "name": PROJET})["id"]


def mettre_a_jour(forcer=False):
    equipe, projet = projet_bibliotheques()
    fid = next((f["id"] for f in rpc("get-project-files", {"projectId": projet}) if f["name"] == NOM), None)
    if fid is None:
        fid = rpc("create-file", {"projectId": projet, "name": NOM})["id"]
    donnees = rpc("get-file", {"id": fid})["data"]
    pages = {donnees["pagesIndex"][p]["name"]: p for p in donnees["pages"]}
    changes = bibli.changements_tokens("defaut")
    if "Composants" not in pages:
        pages["Composants"] = donnees["pages"][0]
        changes.append({"type": "mod-page", "id": pages["Composants"], "name": "Composants"})
    if "Icônes" not in pages:
        pages["Icônes"] = str(uuid.uuid4())
        changes.append({"type": "add-page", "id": pages["Icônes"], "name": "Icônes"})
    existants = {i: o for p in donnees["pagesIndex"].values() for i, o in p["objects"].items()}
    etat = json.load(open(ETAT)) if os.path.exists(ETAT) else {}
    formes = etat.get("formes", {}) if etat.get("fichier") == fid else {}
    groupes, composants = generer(fid)
    ajouts, retraits, modifs, conflits, changes_groupes, neufs, retouches = [], [], [], [], [], [], []
    for groupe, (nom_page, objs) in groupes.items():
        page = pages[nom_page]
        ids = {o["id"] for o in objs}
        # Retouche à la main : une forme déjà poussée par ce script ne ressemble plus à ce qu'il a relu juste après
        retouche = [o["id"] for o in objs if o["id"] in formes and o["id"] in existants
                    and signature(existants[o["id"]], formes[o["id"]]["cles"]) != formes[o["id"]]["lu"]]
        cles = {o["id"]: sorted(set(o) - HORS_SIGNATURE) for o in objs}
        change = [o for o in objs if o["id"] not in existants or formes.get(o["id"], {}).get("gen") != signature(o, cles[o["id"]])]
        if retouche and forcer:
            change = list(objs)
        anciennes = [i for i in formes if formes[i].get("groupe") == groupe and i not in ids and i in existants]
        if not change and not anciennes:
            if retouche:
                retouches.append(groupe)
            continue
        if retouche and not forcer:
            conflits.append(groupe)
            continue
        changes_groupes.append(groupe)
        if groupe in composants and objs[0]["id"] not in existants:
            neufs.append(groupe)
        # Formes changées : modifiées sur place (mod-obj), jamais retirées puis reposées. Penpot verrait sinon une forme supprimée
        # et une nouvelle, et la synchronisation remplacerait la copie dans les maquettes en perdant ses surcharges (texte, couleur)
        racine = objs[0]["id"] if groupe in composants else None
        retraits += [{"type": "del-obj", "id": i, "pageId": page} for i in anciennes if existants[i].get("parentId") not in anciennes]
        ajouts += [{"type": "add-obj", "id": o["id"], "pageId": page, "frameId": o["frameId"], "parentId": o["parentId"], "obj": o}
                   for o in objs if o["id"] not in existants]
        modifs += [(page, o, FIXES_RACINE if o["id"] == racine else HORS_SIGNATURE | {"type"}) for o in change if o["id"] in existants]
    for nom in neufs:
        c = composants[nom]
        ajouts.append({"type": "add-component", "id": c["id"], "name": c["name"], "path": c["path"], "mainInstanceId": c["mainInstanceId"],
                       "mainInstancePage": pages[c["page"]]})
    envoyer(fid, changes + retraits + ajouts)
    if modifs:
        operations = [{"~:type": "~:mod-obj", "~:id": "~u" + o["id"], "~:page-id": "~u" + page,
                       "~:operations": [{"~:type": "~:set", "~:attr": "~:" + kebab(k), "~:val": en_transit(k, x, o["type"])}
                                        for k, x in o.items() if k not in fixes]} for page, o, fixes in modifs]
        for k in range(0, len(operations), 200):
            f = rpc("get-file", {"id": fid})
            transit("update-file", {"~:id": "~u" + fid, "~:session-id": "~u" + str(uuid.uuid4()), "~:revn": f["revn"], "~:vern": f.get("vern", 0),
                                    "~:changes": operations[k:k + 200]})
    # Penpot ne propose « Mettre à jour » aux maquettes que pour un composant dont la date a avancé, et seule une vraie modification
    # (mod-obj qui change une valeur) la fait avancer, pas un retrait ou un ajout de forme : nom de la racine changé puis remis
    racines = [(pages[composants[g]["page"]], composants[g]["mainInstanceId"], groupes[g][1][0]["name"]) for g in changes_groupes
               if g in composants and g not in neufs]
    for suffixe in (" ·", ""):
        for k in range(0, len(racines), 200):
            f = rpc("get-file", {"id": fid})
            transit("update-file", {"~:id": "~u" + fid, "~:session-id": "~u" + str(uuid.uuid4()), "~:revn": f["revn"], "~:vern": f.get("vern", 0),
                                    "~:changes": [{"~:type": "~:mod-obj", "~:id": "~u" + i, "~:page-id": "~u" + page,
                                                   "~:operations": [{"~:type": "~:set", "~:attr": "~:name", "~:val": nom + suffixe}]}
                                                  for page, i, nom in racines[k:k + 200]]})
    rpc("set-file-shared", {"id": fid, "isShared": True})
    # État : ce que le code a dessiné et ce que Penpot en a gardé, pour reconnaître une retouche au prochain passage
    relus = {i: o for p in rpc("get-file", {"id": fid})["data"]["pagesIndex"].values() for i, o in p["objects"].items()}
    nouvel = {} if etat.get("fichier") != fid else dict(formes)
    for groupe, (_, objs) in groupes.items():
        # Seuls les groupes que ce passage vient d'écrire changent d'état : une retouche ne doit jamais passer pour une écriture du script
        if groupe not in changes_groupes and all(o["id"] in nouvel for o in objs):
            continue
        for o in objs:
            c = sorted(set(o) - HORS_SIGNATURE)
            nouvel[o["id"]] = {"groupe": groupe, "cles": c, "gen": signature(o, c), "lu": signature(relus.get(o["id"], {}), c)}
    for i in [i for i in nouvel if i not in relus]:
        del nouvel[i]
    json.dump({"fichier": fid, "formes": nouvel}, open(ETAT, "w"), ensure_ascii=False, indent=0, sort_keys=True)
    return equipe, fid, pages["Composants"], changes_groupes, conflits, neufs, retouches


def kebab(k):
    return "".join("-" + c.lower() if c.isupper() else c for c in k)


def chemin_binaire(segments):
    """Contenu d'un tracé au format binaire de Penpot (penpot/path-data), seul accepté en transit : 28 octets par segment,
    code de commande (int16) et remplissage, puis c1x, c1y, c2x, c2y, x, y en float32."""
    codes = {"move-to": 1, "line-to": 2, "curve-to": 3, "close-path": 4}
    octets = b"".join(struct.pack("<hh6f", codes[s["command"]], 0, *(s.get("params", {}).get(k, 0.0) for k in ("c1x", "c1y", "c2x", "c2y", "x", "y")))
                      for s in segments)
    return ["~#penpot/path-data", "~b" + base64.b64encode(octets).decode()]


def en_transit(attr, v, type_forme=None):
    """Valeur JSON d'un attribut de forme vers transit : rectangles, points, matrices et tracés étiquetés, clés en mots-clés."""
    if attr == "content" and type_forme == "path":
        return chemin_binaire(v)
    if attr == "selrect":
        return ["~#rect", {"~:" + k: x for k, x in v.items()}]
    if attr == "points":
        return [["~#point", {"~:" + k: x for k, x in p.items()}] for p in v]
    if attr in ("transform", "transformInverse"):
        return ["~#matrix", {"~:" + k: x for k, x in v.items()}]
    if attr in MOTS_CLES and isinstance(v, str):
        return "~:" + v
    if isinstance(v, dict):
        return {"~:" + kebab(k): en_transit(k, x) for k, x in v.items()}
    if isinstance(v, list):
        return [en_transit("", x) for x in v]
    return v


def fichier():
    """Id de la bibliothèque (créée si elle manque)."""
    _, projet = projet_bibliotheques()
    existant = next((f["id"] for f in rpc("get-project-files", {"projectId": projet}) if f["name"] == NOM), None)
    return existant or mettre_a_jour()[1]


if __name__ == "__main__":
    for fn, params in bibli.CATALOGUE.values():
        fn(**params)
    mesurer()
    equipe, fid, page, changes, conflits, neufs, retouches = mettre_a_jour(forcer="--forcer" in sys.argv)
    print(f"{NOM} : {len(bibli.CATALOGUE)} composants, {len(changes)} groupes mis à jour, dont {len(neufs)} composants nouveaux")
    if changes:
        print("  Mis à jour :", ", ".join(changes[:20]) + (" …" if len(changes) > 20 else ""))
        print("  Les maquettes liées proposent « Mettre à jour » : python3 synchroniser.py pour l'accepter dans chacune.")
    if conflits:
        print("  Retouchés à la main dans Penpot, NON écrasés (--forcer pour écraser) :", ", ".join(conflits))
    if retouches:
        print("  Retouchés à la main, code inchangé, laissés tels quels :", ", ".join(retouches))
    print(f"{PENPOT}/#/workspace?team-id={equipe}&file-id={fid}&page-id={page}")
    if icones.MANQUANTES:
        print("Icônes hors sprite :", ", ".join(sorted(icones.MANQUANTES)))
