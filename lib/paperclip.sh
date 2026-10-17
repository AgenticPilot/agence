# shellcheck shell=bash
# Fonctions Paperclip communes au dépôt installation (Paperclip perso) et au dépôt agence (Paperclip de l'agence) :
# rendu d'un paquet d'organisation, import, agents manquants, consignes, routines. Chargé par source.
# Chaque fonction prend l'adresse de l'instance sans /api (http://127.0.0.1:3102) ; les messages passent par vert, jaune et rouge
# si l'appelant les définit. Prérequis : curl, jq, python3, la CLI paperclipai.

declare -F vert  >/dev/null || vert()  { printf '\033[1;32m%s\033[0m\n' "$*"; }
declare -F jaune >/dev/null || jaune() { printf '\033[1;33m%s\033[0m\n' "$*"; }
declare -F rouge >/dev/null || rouge() { printf '\033[1;31m%s\033[0m\n' "$*"; }

# Copie des fichiers d'un paquet avec les gabarits remplacés par les valeurs de la machine : rendre_paquet <source> <destination>
#   {{MAISON}}  dossier personnel réel du compte (AGENCE_MAISON, sinon celui de l'utilisateur)
#   {{MACHINE}} nom de la machine sur Tailscale (NOM_MACHINE de machine.conf ou agence.conf)
#   {{GITHUB}}  compte GitHub (GITHUB_COMPTE)
# PAPERCLIP_MAISON_RENDUE : chemin écrit à la place de {{MAISON}}, quand les agents voient le dossier personnel sous un autre
# nom que le vrai (conteneur anonyme) ; réglages de la machine lus, eux, dans le vrai dossier personnel.
rendre_paquet() {
  local source=$1 dest=$2 maison machine github f conf
  maison=${AGENCE_MAISON:-$(getent passwd "$(id -un)" | cut -d: -f6)}
  # shellcheck disable=SC1090
  machine=$(for conf in "$maison/.config/installation/machine.conf" "$maison/.config/agence/agence.conf"; do [ -f "$conf" ] && HOME=$maison . "$conf"; done; echo "${NOM_MACHINE:-localhost}")
  # shellcheck disable=SC1090
  github=$(for conf in "$maison/.config/installation/machine.conf" "$maison/.config/agence/agence.conf"; do [ -f "$conf" ] && HOME=$maison . "$conf"; done; echo "${GITHUB_COMPTE:-}")
  [ -d "$source" ] || { rouge "rendre_paquet : $source introuvable"; return 1; }
  mkdir -p "$dest"
  (cd "$source" && find . -type f) | while read -r f; do
    mkdir -p "$dest/$(dirname "$f")"
    if grep -Iq . "$source/$f" 2>/dev/null; then
      sed -e "s#{{MAISON}}#${PAPERCLIP_MAISON_RENDUE:-$maison}#g" -e "s#{{MACHINE}}#$machine#g" -e "s#{{GITHUB}}#$github#g" "$source/$f" > "$dest/$f"
    else cp "$source/$f" "$dest/$f"; fi
  done
}

# Identifiant de l'organisation active de ce nom, vide si absente : id_organisation <api> <nom>
id_organisation() { curl -fs "$1/api/companies" | jq -r --arg n "$2" '.[] | select(.name == $n and .status != "archived") | .id'; }

# Organisation importée depuis un paquet rendu si absente, agents en pause ; présente, agents manquants ajoutés et consignes
# publiées. Affiche son identifiant : organisation_paperclip <api> <nom> <paquet rendu> [inclusions de l'import]
organisation_paperclip() {
  local api=$1 nom=$2 paquet=$3 inclure=${4:-company,agents,projects} id a
  id=$(id_organisation "$api" "$nom")
  if [ -n "$id" ]; then
    vert "Paperclip : organisation $nom déjà présente" >&2
    agents_paperclip "$api" "$id" "$paquet" >&2
    instructions_paperclip "$api" "$id" "$paquet" >&2
  elif paperclipai company import "$paquet" --api-base "$api" --target new --new-company-name "$nom" --include "$inclure" --yes >/dev/null; then
    id=$(id_organisation "$api" "$nom")
    for a in $(curl -fs "$api/api/companies/$id/agents" | jq -r '.[].id'); do paperclipai agent pause "$a" --api-base "$api" >/dev/null; done
    vert "Paperclip : organisation $nom importée, agents en pause" >&2
  else rouge "Paperclip : import de l'organisation $nom impossible" >&2; return 1; fi
  echo "$id"
}

# Agents du paquet absents de l'organisation : importés, mis en pause et reliés à la connexion Claude des autres
# (celle que pose connecter-claude). Un agent déjà là n'est pas touché : agents_paperclip <api> <orga> <paquet rendu>
agents_paperclip() {
  local api=$1 orga=$2 paquet=$3 avant a lien n=0
  avant=$(curl -fs "$api/api/companies/$orga/agents" | jq -r '.[].id')
  paperclipai company import "$paquet" --api-base "$api" --target existing -C "$orga" --include agents --collision skip --yes >/dev/null \
    || rouge "Paperclip : import des agents manquants impossible"
  lien=$(curl -fs "$api/api/companies/$orga/agents" | jq -c '[.[] | select(.runtimeConfig.aiConnection.connectionId != null)][0].runtimeConfig.aiConnection // empty')
  for a in $(curl -fs "$api/api/companies/$orga/agents" | jq -r '.[].id'); do
    grep -qx "$a" <<< "$avant" && continue
    paperclipai agent pause "$a" --api-base "$api" >/dev/null
    [ -n "$lien" ] && curl -fs "$api/api/agents/$a" | jq -c --argjson l "$lien" '{runtimeConfig: ((.runtimeConfig // {}) + {aiConnection: $l})}' \
      | curl -fs -o /dev/null -m 120 -X PATCH -H 'Content-Type: application/json' --data @- "$api/api/agents/$a"
    n=$((n + 1))
  done
  vert "Paperclip : $n agent(s) ajouté(s), en pause"
}

# Consignes des agents en service remplacées par celles du paquet (AGENTS.md rendu, sans l'en-tête qui ne sert qu'à l'import),
# seulement quand elles diffèrent. Le paquet fait foi : une modification faite dans l'interface est écrasée.
# instructions_paperclip <api> <orga> <paquet rendu>
instructions_paperclip() {
  local api=$1 orga=$2 paquet=$3 t id cle maj=()
  t=$(mktemp -d)
  while IFS=$'\t' read -r id cle; do
    [ -f "$paquet/agents/$cle/AGENTS.md" ] || continue
    python3 -c 'import re,sys; print(re.sub(r"^---\n.*?\n---\n\n?", "", open(sys.argv[1]).read(), flags=re.S), end="")' "$paquet/agents/$cle/AGENTS.md" > "$t/neuf.md"
    curl -fs "$api/api/agents/$id/instructions-bundle/file?path=AGENTS.md" | jq -j '.content // ""' > "$t/actuel.md"
    # Identiques au retour à la ligne final près : rien à publier
    python3 -c 'import sys; a, b = (open(f).read().rstrip("\n") for f in sys.argv[1:]); sys.exit(a != b)' "$t/neuf.md" "$t/actuel.md" && continue
    if jq -n --rawfile c "$t/neuf.md" '{path: "AGENTS.md", content: $c}' \
      | curl -fs -o /dev/null -X PUT -H 'Content-Type: application/json' --data @- "$api/api/agents/$id/instructions-bundle/file"; then
      maj+=("$cle")
    else rouge "Paperclip : consignes de $cle non publiées"; fi
  done < <(curl -fs "$api/api/companies/$orga/agents" | jq -r '.[] | select(.status != "terminated") | [.id, .urlKey] | @tsv')
  rm -rf "$t"
  vert "Paperclip : consignes à jour${maj[*]:+, publiées pour ${maj[*]}}"
}

# Routines du paquet (routines/<nom>.md : en-tête JSON entre deux lignes ---, puis la consigne) absentes de l'organisation,
# retrouvées par leur titre : créées en pause avec leurs déclencheurs. Pour chaque webhook créé, un script de déclenchement
# <dossier>/<nom>.sh (droits 600, porte le secret, jamais versionné). Une routine déjà là n'est pas touchée.
# routines_paperclip <api> <orga> <paquet rendu> <dossier des scripts>
routines_paperclip() {
  local api=$1 orga=$2 paquet=$3 scripts=$4 f n=0
  [ -d "$paquet/routines" ] || return 0
  mkdir -p "$scripts"
  for f in "$paquet"/routines/*.md; do
    python3 - "$f" "$api" "$orga" "$scripts" <<'PY' && n=$((n + 1))
import json, os, re, sys, urllib.request
fichier, api, orga, scripts = sys.argv[1:5]
def appel(methode, chemin, corps=None):
    req = urllib.request.Request(f"{api}/api{chemin}", method=methode, data=None if corps is None else json.dumps(corps).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"null")
entete, consigne = re.match(r"^---\n(.*?)\n---\n\n?(.*)$", open(fichier).read(), re.S).groups()
r = json.loads(entete)
if any(x["title"] == r["titre"] and x["status"] != "archived" for x in appel("GET", f"/companies/{orga}/routines")):
    sys.exit(1)
agents = {a["urlKey"]: a["id"] for a in appel("GET", f"/companies/{orga}/agents")}
projets = {p["name"]: p["id"] for p in appel("GET", f"/companies/{orga}/projects")}
cree = appel("POST", f"/companies/{orga}/routines", {
    "title": r["titre"], "description": consigne, "assigneeAgentId": agents.get(r["agent"]), "projectId": projets.get(r.get("projet")),
    "priority": r.get("priorite", "medium"), "concurrencyPolicy": r.get("concurrence"), "catchUpPolicy": r.get("rattrapage"), "status": "paused"})
for d in r["declencheurs"]:
    t = appel("POST", f"/routines/{cree['id']}/triggers", d)
    secret, public = (t.get("secretMaterial") or {}).get("webhookSecret"), (t.get("trigger") or {}).get("publicId")
    if d["kind"] == "webhook" and secret and public:
        nom = os.path.join(scripts, os.path.basename(fichier).removesuffix(".md") + ".sh")
        with open(os.open(nom, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as s:
            s.write(f"#!/usr/bin/env bash\n# Déclenche la routine « {r['titre']} ». Porte un secret : droits 600, ne pas versionner.\n"
                    f"# Créé par routines_paperclip (paperclip-commun).\nset -euo pipefail\n"
                    f"curl -fsS -X POST -H 'Authorization: Bearer {secret}' -H 'Content-Type: application/json' -d '{{\"source\":\"manual\"}}' \\\n"
                    f"  '{api}/api/routine-triggers/public/{public}/fire'\n")
PY
  done
  vert "Paperclip : $n routine(s) créée(s), en pause"
}
