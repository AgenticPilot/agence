#!/usr/bin/env python3
# bibliotheque.py : (re)crée dans Penpot le fichier partagé « Bibliothèque boilerplates-ui » (équipe Default, projet « Sites clients ») :
# tokens de boilerplates-ui + une charte par site (thèmes « Charte/<site> »), composants dessinés d'après son CSS, icônes du sprite
# et celles utilisées par les maquettes hors sprite. Le recréer casse les liens : relancer ensuite generer.py sur chaque site.
import uuid

import bibli
import chartes
import icones
from maquette import RACINE, geo, mesurer, rpc

NOM = "Bibliothèque boilerplates-ui"


def titre(nom, x, y, page, taille=24):
    i = str(uuid.uuid4())
    feuille = {"text": nom, "fontId": bibli.POLICE, "fontFamily": bibli.POLICE, "fontVariantId": "bold", "fontSize": str(taille),
               "fontWeight": "700", "fontStyle": "normal", "fills": [{"fillColor": "#111827", "fillOpacity": 1}]}
    obj = {"id": i, "type": "text", "name": nom, **geo(x, y, 900, taille * 1.3), "parentId": RACINE, "frameId": RACINE, "growType": "fixed",
           "fills": [], "strokes": [], "content": {"type": "root", "children": [{"type": "paragraph-set", "children": [
               {"type": "paragraph", "children": [feuille], **{k: v for k, v in feuille.items() if k != "text"}}]}]}}
    return {"type": "add-obj", "id": i, "pageId": page, "frameId": RACINE, "parentId": RACINE, "obj": obj}


def envoyer(f, changes):
    for k in range(0, len(changes), 400):
        rpc("update-file", {"id": f["id"], "sessionId": str(uuid.uuid4()), "revn": f["revn"], "vern": f.get("vern", 0),
                            "changes": changes[k:k + 400]})
        f = rpc("get-file", {"id": f["id"]})
    return f


def creer():
    equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == "Default")
    projet = next((p["id"] for p in rpc("get-projects", {"teamId": equipe}) if p["name"] == "Sites clients"), None) \
        or rpc("create-project", {"teamId": equipe, "name": "Sites clients"})["id"]
    for f in rpc("get-project-files", {"projectId": projet}):
        if f["name"] == NOM:
            rpc("delete-file", {"id": f["id"]})
    f = rpc("create-file", {"projectId": projet, "name": NOM})
    p_composants, p_icones = f["data"]["pages"][0], str(uuid.uuid4())
    v = chartes.valeurs("defaut")
    changes = bibli.changements_tokens("defaut") + [{"type": "mod-page", "id": p_composants, "name": "Composants"},
                                                    {"type": "add-page", "id": p_icones, "name": "Icônes"}]
    groupes = {}
    for nom in bibli.CATALOGUE:
        groupes.setdefault(nom.split("/")[0], []).append(nom)
    y = 0
    for groupe, noms in groupes.items():
        icone = groupe.startswith("Icône")
        page = p_icones if icone else p_composants
        if icone:
            y_icone = 0 if groupe == "Icône" else 200
            changes.append(titre(groupe, 0, y_icone, page))
            for k, nom in enumerate(noms):
                changes += [{"type": "add-obj", "id": o["id"], "pageId": page, "frameId": o["frameId"], "parentId": o["parentId"], "obj": o}
                            for o in bibli.principal(nom, (k % 12) * 64, y_icone + 80 + (k // 12) * 64, f["id"], v)]
            continue
        changes.append(titre(groupe, 0, y, page))
        x, h_rangee = 0, 0
        for nom in noms:
            l, h = bibli.taille(nom)
            changes += [{"type": "add-obj", "id": o["id"], "pageId": page, "frameId": o["frameId"], "parentId": o["parentId"], "obj": o}
                        for o in bibli.principal(nom, x, y + 80, f["id"], v)]
            x += max(l, 160) + 40
            h_rangee = max(h_rangee, h)
        y += 80 + h_rangee + 100
    for nom in bibli.CATALOGUE:
        chemin, court = nom.rsplit("/", 1)
        page = p_icones if chemin.startswith("Icône") else p_composants
        changes.append({"type": "add-component", "id": bibli.id_composant(nom), "name": court, "path": chemin,
                        "mainInstanceId": bibli.id_principal(nom, f"/{bibli.CATALOGUE[nom][0](**bibli.CATALOGUE[nom][1]).nom}"),
                        "mainInstancePage": page})
    f = envoyer(f, changes)
    rpc("set-file-shared", {"id": f["id"], "isShared": True})
    return f, p_composants, p_icones


def fichier():
    """Id de la bibliothèque existante (la crée si elle manque)."""
    equipe = next(t["id"] for t in rpc("get-teams", {}) if t["name"] == "Default")
    projet = next(p["id"] for p in rpc("get-projects", {"teamId": equipe}) if p["name"] == "Sites clients")
    existant = next((f["id"] for f in rpc("get-project-files", {"projectId": projet}) if f["name"] == NOM), None)
    return existant or creer()[0]["id"]


if __name__ == "__main__":
    for fn, params in bibli.CATALOGUE.values():
        fn(**params)
    mesurer()
    f, pc, pi = creer()
    print(f"{NOM} : {len(bibli.CATALOGUE)} composants")
    print(f"http://127.0.0.1:9001/#/workspace?team-id=90da2c4d-6f48-8148-8008-c74a923f7322&file-id={f['id']}&page-id={pc}")
    if icones.MANQUANTES:
        print("Icônes hors sprite :", ", ".join(sorted(icones.MANQUANTES)))
