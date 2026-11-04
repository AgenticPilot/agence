# shellcheck shell=bash
# Organisation Paperclip « Agence » : règles rendues pour cette machine, import de l'organisation, réglages de l'instance.
# Chargé par install.sh (source) : utilise ses variables (ICI, DONNEES, NOM, COURRIEL, SERVICES…).

# Dossier personnel vu par les agents dans le conteneur Paperclip (compose.yaml) : les règles, consignes et skills sont rendues
# avec ce chemin anonyme, jamais avec le vrai (rendre_paquet de paperclip-commun)
export PAPERCLIP_MAISON_RENDUE=/home/humain

# Règles de l'organisation, rendues avec les chemins et le nom de cette machine ; mémoire liée au dépôt
regles_paperclip() {
  local D=~/.config/paperclip/instructions/pro; [ -L "$D" ] && rm "$D"
  charger_paperclip_commun || return 1
  rendre_paquet "$ICI/services/paperclip/regles" "$D"
  mkdir -p ~/.config/memoire
  [ -e ~/.config/memoire/pro ] || ln -s "$ICI/services/paperclip/memoire" ~/.config/memoire/pro
  vert "Règles rendues dans $D, mémoire liée au dépôt"
}

# Skills de l'agence (services/paperclip/skills, source unique, que ~/.claude/skills peut lier) : copiées dans le dossier
# de skills géré par Paperclip pour l'organisation (gabarits {{MAISON}}, {{MACHINE}} remplacés), importées dans sa bibliothèque, puis données à chaque agent selon ses
# consignes : les skills Paperclip de son champ `skills` et celles de l'agence de son champ `skillsAgence`, rien d'autre
# (mode replace : une skill retirée des consignes est retirée à l'agent). Relançable : une skill déjà importée est mise à jour.
skills_paperclip() {
  local api=$1 orga racine s cle a cle_url f voulues
  declare -A cles=()
  orga=$(curl -fs "$api/companies" | jq -r '.[] | select(.name == "Agence" and .status != "archived") | .id')
  [ -n "$orga" ] || return 0
  racine="$DONNEES/paperclip/instances/default/skills/$orga"; mkdir -p "$racine"
  for s in "$ICI"/services/paperclip/skills/*/; do
    s=$(basename "$s"); rm -rf "${racine:?}/$s"; rendre_paquet "$ICI/services/paperclip/skills/$s" "$racine/$s"   # gabarits {{MAISON}}…
    cle=$(curl -fs -X POST -H 'Content-Type: application/json' "$api/companies/$orga/skills/import" \
      -d "{\"source\":\"/paperclip/instances/default/skills/$orga/$s\"}" | jq -r '.imported[0].key // empty')
    if [ -n "$cle" ]; then cles[$s]=$cle; else rouge "Paperclip : skill $s non importée"; fi
  done
  while read -r a cle_url; do
    f="$ICI/services/paperclip/agents/$cle_url/AGENTS.md"; [ -f "$f" ] || continue
    voulues=()
    while read -r s; do voulues+=("$s"); done < <(awk 'NR == 1 { next } /^---$/ { exit } /^[a-zA-Z]/ { f = /^skills:/ ? 1 : /^skillsAgence:/ ? 2 : 0; next }
      f { sub(/^ *- */, ""); gsub(/"/, ""); if ($0 != "") print (f == 2 ? "agence:" : "") $0 }' "$f" \
      | while read -r s; do case $s in agence:*) s=${s#agence:}; [ -n "${cles[$s]:-}" ] && echo "${cles[$s]}" || rouge "Paperclip : skill $s inconnue ($cle_url)" >&2 ;; *) echo "$s" ;; esac; done)
    jq -nc '{mode: "replace", desiredSkills: $ARGS.positional}' --args "${voulues[@]}" \
      | curl -fs -o /dev/null -X POST -H 'Content-Type: application/json' --data @- "$api/agents/$a/skills/sync" \
      || rouge "Paperclip : skills non données à l'agent $cle_url"
  done < <(curl -fs "$api/companies/$orga/agents" | jq -r '.[] | select(.status != "terminated") | "\(.id) \(.urlKey)"')
  vert "Paperclip : ${#cles[@]} skills de l'agence importées, données à chaque agent selon ses consignes"
}

# Réglages d'exécution des agents déjà présents (agents_paperclip n'importe que les manquants) : adaptateur, modèle, effort, arguments
# (conseiller), plafond de tours, délai d'un run et variables d'environnement (dossier personnel anonyme, PATH des commandes), repris de .paperclip.yaml et posés par PATCH seulement s'ils diffèrent. Relançable.
reglages_paperclip() {
  local api=$1 orga
  orga=$(curl -fs "$api/companies" | jq -r '.[] | select(.name == "Agence" and .status != "archived") | .id')
  [ -n "$orga" ] || return 0
  curl -fs "$api/companies/$orga/agents" | python3 -c '
import json, sys, yaml
voulus = yaml.safe_load(open(sys.argv[1]))["agents"]
for a in json.load(sys.stdin):
    v = voulus.get(a["urlKey"], {}).get("adapter", {}).get("config")
    if a["status"] == "terminated" or v is None: continue
    cfg = a.get("adapterConfig") or {}
    voulu = {k: v.get(k, [] if k == "extraArgs" else None) for k in ("model", "effort", "extraArgs", "maxTurnsPerRun", "timeoutSec", "env")}
    # env : Paperclip masque les valeurs à la lecture, on compare les noms des variables
    pareil = lambda k, x: set(cfg.get(k) or {}) == set(x or {}) if k == "env" else (cfg.get(k) or ([] if k == "extraArgs" else None)) == x
    patch = {k: x for k, x in voulu.items() if not pareil(k, x)}
    type_voulu = voulus[a["urlKey"]]["adapter"].get("type")
    corps = {"adapterConfig": patch} if patch else {}
    if type_voulu and a.get("adapterType") != type_voulu: corps["adapterType"] = type_voulu
    if corps: print(a["id"], a["urlKey"], json.dumps(corps))
' "$ICI/services/paperclip/.paperclip.yaml" | while read -r id cle corps; do
    if curl -fs -o /dev/null -X PATCH -H 'Content-Type: application/json' "$api/agents/$id" -d "$corps"; then vert "Paperclip : réglages de $cle mis à jour ($corps)"
    else rouge "Paperclip : réglages de $cle refusés ($corps)"; fi
  done
}

# Fonctions communes à ce dépôt et au dépôt installation (rendu d'un paquet, import, agents manquants, consignes, routines,
# connecter-claude) : dépôt paperclip-commun, cloné à côté de ce dépôt s'il manque (PAPERCLIP_COMMUN pour un autre chemin)
charger_paperclip_commun() {
  PAPERCLIP_COMMUN=${PAPERCLIP_COMMUN:-$(dirname "$ICI")/paperclip-commun}
  [ -f "$PAPERCLIP_COMMUN/lib/paperclip.sh" ] || git clone -q "https://github.com/${GITHUB_COMPTE:?GITHUB_COMPTE manquant dans agence.conf}/paperclip-commun.git" "$PAPERCLIP_COMMUN" \
    || { rouge "Paperclip : dépôt paperclip-commun introuvable et non cloné ($PAPERCLIP_COMMUN)"; return 1; }
  # shellcheck source=/dev/null
  . "$PAPERCLIP_COMMUN/lib/paperclip.sh"
}

# Paquet de l'organisation rendu pour cette machine dans <dossier> : consignes des agents, projets, sans les fichiers du service
paquet_paperclip() {
  rendre_paquet "$ICI/services/paperclip" "$1"
  rm -rf "$1/compose.yaml" "$1/service.conf" "$1/preparer.sh" "$1/rendre.sh" "$1/regles" "$1/memoire" "$1/memoire.mjs"
}

# 6. Organisation Paperclip « Agence », importée si absente dans le Paperclip de l'agence, agents en pause
#    (CLI paperclipai de la machine, pointée sur le service paperclip)
organisation_agence() {
  local api t orga
  api="http://127.0.0.1:$(conf paperclip PORT)"
  if ! command -v paperclipai >/dev/null; then
    jaune "Paperclip : CLI paperclipai absente, organisation à importer à la main depuis $ICI/services/paperclip (consignes rendues par rendre.sh)."
  elif attendre "$api/api/health" && charger_paperclip_commun; then
    t=$(mktemp -d); paquet_paperclip "$t"
    orga=$(organisation_paperclip "$api" Agence "$t")
    # Routines de l'agence (services/paperclip/routines), créées en pause ; scripts de déclenchement manuel à côté
    [ -n "$orga" ] && routines_paperclip "$api" "$orga" "$t" ~/.config/paperclip-agence/declencheurs
    rm -rf "$t"
    # Fonctions expérimentales de l'instance : discussion avec les agents, décisions, résumés, cartes d'état, espaces isolés
    curl -fs -X PATCH -H 'Content-Type: application/json' -o /dev/null "$api/api/instance/settings/experimental" \
      -d '{"enableAgentChat":true,"enableDecisions":true,"enableSummaries":true,"enableStatusCards":true,"enableIsolatedWorkspaces":true,"enableFirstTaskPlanProposal":true}' \
      && vert "Paperclip : discussion, décisions, résumés et cartes d'état activés" || rouge "Paperclip : fonctions expérimentales non activées"
    skills_paperclip "$api/api"
    reglages_paperclip "$api/api"
    # Abonnement Claude, seulement s'il reste un agent claude_local (modèle local par défaut : adaptateur pi_local et Colibri) :
    # deux connexions dans le navigateur, possibles seulement depuis un terminal
    if ! grep -q 'type: "claude_local"' "$ICI/services/paperclip/.paperclip.yaml"; then
      vert "Paperclip : agents sur le modèle local (pi et Colibri), pas d'abonnement Claude à connecter"
    elif [ -t 0 ]; then bash "$PAPERCLIP_COMMUN/connecter-claude" "$ICI/services/paperclip" Agence
    else jaune "Paperclip : lancer connecter-claude dans un terminal, sinon aucun agent ne tourne."; fi
  fi
}
