#!/usr/bin/env bash
# Installation de l'agence, autonome : il suffit de Docker (et de Tailscale pour joindre les outils depuis d'autres appareils).
# Usage : bash install.sh                 tout : services, comptes, commandes, règles, jetons, données, organisation Paperclip
#         bash install.sh kimai teable    seulement ces services (et leur compte)
#         bash install.sh --verifier      valide chaque compose.yaml sans rien lancer
#         bash install.sh --arreter s…    arrête ces services ; --demarrer s… les relance ; --etat : état de chaque service
# Réglages : ~/.config/agence/agence.conf (modèle : agence.conf.exemple), créé au premier lancement. Le machine.conf du dépôt
# installation est lu avant s'il existe (nom de la machine, dossier des données…), agence.conf a le dernier mot.
# Relançable sans risque : un compte, un jeton ou une donnée qui existe est gardé.
set -uo pipefail
ICI=$(cd "$(dirname "$0")" && pwd)
CONF=~/.config/agence/agence.conf
vert()  { printf '\033[1;32m%s\033[0m\n' "$*"; }
jaune() { printf '\033[1;33m%s\033[0m\n' "$*"; }
rouge() { printf '\033[1;31m%s\033[0m\n' "$*"; }
gen()   { tr -dc 'A-Za-z0-9' </dev/urandom | head -c 24; }
hex()   { tr -dc 'a-f0-9' </dev/urandom | head -c "$1"; }   # clés de chiffrement à longueur imposée

if [ ! -f "$CONF" ]; then
  mkdir -p "$(dirname "$CONF")"
  nom=$(tailscale status --json 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin)["Self"]["DNSName"].rstrip("."))' 2>/dev/null)
  sed "s|^NOM_MACHINE=.*|NOM_MACHINE=${nom:-localhost}|" "$ICI/agence.conf.exemple" > "$CONF"
  jaune "Réglages créés : $CONF (nom de la machine : ${nom:-localhost}). Les relire, puis relancer si besoin."
fi
# shellcheck disable=SC1090
[ -f ~/.config/installation/machine.conf ] && . ~/.config/installation/machine.conf
# shellcheck disable=SC1090
. "$CONF"
DONNEES="${DONNEES_SERVICES:-$HOME/services}"
NOM="${NOM_MACHINE:-localhost}"; COURRIEL="${COURRIEL:-admin@outils.local}"
GH="${GITHUB_COMPTE:-}"; read -r -a MIROIRS <<< "${MIROIRS_GITHUB:-}"
if [ "${INSCRIPTIONS:-non}" = oui ]; then INSCRIPTION_PENPOT=enable-registration; else INSCRIPTION_PENPOT=disable-registration; fi
mapfile -t TOUS < <(cd "$ICI/services" && ls -d */ | tr -d /)
read -r -a SERVICES <<< "${AGENCE_SERVICES:-${TOUS[*]}}"

MODE=installer
case "${1:-}" in --verifier|--arreter|--demarrer|--etat) MODE=${1#--}; shift ;; esac
case $MODE in arreter|demarrer) [ $# -gt 0 ] || { rouge "Préciser les services : install.sh --$MODE kimai teable"; exit 1; } ;; esac
PARTIEL=""; [ $# -gt 0 ] && { SERVICES=("$@"); PARTIEL=1; }

# Variables communes aux compose.yaml de l'agence, dans un fichier à elle (celui d'installation n'est jamais touché)
COMMUN="$DONNEES/agence.env"
ecrire_commun() {
  mkdir -p "$DONNEES" && chmod 700 "$DONNEES"
  printf 'DONNEES=%s\nMAISON=%s\nCOURRIEL=%s\nNOM=%s\nPUID=%s\nPGID=%s\nINSCRIPTION_PENPOT=%s\n' \
    "$DONNEES" "$HOME" "$COURRIEL" "$NOM" "$(id -u)" "$(id -g)" "$INSCRIPTION_PENPOT" > "$COMMUN"
}
# Mots de passe d'un service : créés une fois dans <données>/<service>/secrets.env, jamais réécrits.
# VARIABLE seule : 24 caractères alphanumériques ; VARIABLE:hexN : N caractères hexadécimaux (clés de chiffrement).
secrets() {   # secrets <service> <VARIABLE[:hexN]>...
  local f="$DONNEES/$1/secrets.env" v nom; shift; mkdir -p "$(dirname "$f")"; touch "$f"; chmod 600 "$f"
  for v in "$@"; do
    nom=${v%%:*}; grep -q "^$nom=" "$f" && continue
    case $v in *:hex*) echo "$nom=$(hex "${v##*:hex}")" >> "$f" ;; *) echo "$nom=$(gen)" >> "$f" ;; esac
  done
}
compose() {   # compose <service> <arguments de docker compose>...
  local s=$1; shift
  sudo docker compose -p "$s" -f "$ICI/services/$s/compose.yaml" --env-file "$COMMUN" --env-file "$DONNEES/$s/secrets.env" "$@"
}
conf() { ( set +u; . "$ICI/services/$1/service.conf" 2>/dev/null; eval "printf '%s' \"\${$2:-}\"" ); }   # conf <service> <VARIABLE>

if [ "$MODE" = verifier ]; then
  DONNEES=$(mktemp -d); COMMUN="$DONNEES/agence.env"; ecrire_commun; e=0
  for s in "${TOUS[@]}"; do
    mkdir -p "$DONNEES/$s"; printf '%s=x\n' ADMIN_PASSWORD DB_PASSWORD DB_ROOT_PASSWORD SECRET_KEY PENPOT_SECRET_KEY REDIS_PASSWORD APP_SECRET INSTANCE_ID BETTER_AUTH_SECRET > "$DONNEES/$s/secrets.env"
    if docker compose -p "$s" -f "$ICI/services/$s/compose.yaml" --env-file "$COMMUN" --env-file "$DONNEES/$s/secrets.env" config -q; then vert "✔ $s"; else rouge "✘ $s"; e=1; fi
  done
  rm -rf "$DONNEES"; exit $e
fi

command -v docker >/dev/null || { rouge "Docker absent : l'installer d'abord."; exit 1; }
ecrire_commun

if [ "$MODE" != installer ]; then
  for s in "${SERVICES[@]}"; do
    [ -f "$DONNEES/$s/secrets.env" ] || { jaune "$s : pas installé sur cette machine"; continue; }
    case $MODE in
      arreter)  compose "$s" stop  >/dev/null 2>&1 && vert "$s arrêté"  || rouge "$s : arrêt impossible" ;;
      demarrer) compose "$s" start >/dev/null 2>&1 && vert "$s relancé" || rouge "$s : relance impossible" ;;
      etat)
        n=$(compose "$s" ps --status running -q 2>/dev/null | wc -l); t=$(compose "$s" ps -a -q 2>/dev/null | wc -l)
        if [ "$t" -eq 0 ]; then jaune "$s : aucun conteneur"; elif [ "$n" -eq "$t" ]; then vert "$s : en marche ($n/$t)"
        else rouge "$s : $n/$t conteneurs en marche"; fi ;;
    esac
  done
  exit 0
fi

# Dossiers où l'image écrit avec son propre utilisateur : ouverts en écriture. Sans risque, car la racine des données
# est en 700 : aucun autre compte de la machine ne peut y entrer.
ouvrir() { chmod 777 "$@"; }
attendre() { local i; for i in $(seq 1 90); do curl -fs -o /dev/null "$1" && return 0; sleep 2; done; rouge "$1 ne répond pas."; return 1; }
json() { curl -fs -o /dev/null -H 'Content-Type: application/json' -X POST -d "$2" "$1"; }
# Compte administrateur et réglages de premier démarrage, une seule fois (repère .compte-cree), par le compte.sh du service
compte() {
  local s=$1 R="$DONNEES/$1/.compte-cree" P f="$ICI/services/$1/compte.sh"
  { [ -f "$R" ] || [ ! -f "$f" ]; } && return 0
  P=$(sed -n 's/^ADMIN_PASSWORD=//p' "$DONNEES/$s/secrets.env" 2>/dev/null)
  # shellcheck disable=SC1090
  . "$f" && touch "$R" && vert "$s : compte administrateur et réglages de premier démarrage faits" \
    || rouge "$s : compte administrateur ou réglages de premier démarrage impossibles, à faire à la main."
}

# 1. Services, avec leur préparation (dossiers, secrets), leur compte et ce qui suit chaque démarrage
for s in "${SERVICES[@]}"; do
  [ -f "$ICI/services/$s/compose.yaml" ] || { rouge "Service inconnu : $s"; continue; }
  D="$DONNEES/$s"; mkdir -p "$D"; touch "$D/secrets.env"
  # shellcheck disable=SC1090
  [ -f "$ICI/services/$s/preparer.sh" ] && . "$ICI/services/$s/preparer.sh"
  compose "$s" up -d && vert "$s démarré" && compte "$s"
  # shellcheck disable=SC1090
  [ -f "$ICI/services/$s/apres.sh" ] && . "$ICI/services/$s/apres.sh"
done

# Publication sur le réseau Tailscale seulement, en HTTP (Tailscale chiffre déjà le trafic), même port qu'en local
if command -v tailscale >/dev/null && tailscale status >/dev/null 2>&1; then
  for s in "${SERVICES[@]}"; do
    p=$(conf "$s" PORT); [ -n "$p" ] || continue
    timeout 20 tailscale serve --bg --http="$p" "http://127.0.0.1:$p" >/dev/null || jaune "tailscale serve ($s) a échoué."
  done
  vert "Outils publiés sur Tailscale, sur http://$NOM:<port>"
else
  jaune "Tailscale n'est pas connecté : outils visibles seulement sur cette machine."
fi
for s in "${SERVICES[@]}"; do m=$(NOM=$NOM conf "$s" MESSAGE); [ -n "$m" ] && jaune "$m"; done
[ -n "$PARTIEL" ] && exit 0

# 2. Commandes des agents
mkdir -p ~/.local/bin
for o in "$ICI"/outils/*; do ln -sfn "$o" ~/.local/bin/"$(basename "$o")"; done
vert "Commandes liées dans ~/.local/bin : $(cd "$ICI/outils" && echo *)"

# 3. Règles de l'organisation, rendues avec les chemins et le nom de cette machine ; mémoire liée au dépôt
D=~/.config/paperclip/instructions/pro; [ -L "$D" ] && rm "$D"
bash "$ICI/services/paperclip/rendre.sh" "$ICI/services/paperclip/regles" "$D"
mkdir -p ~/.config/memoire
[ -e ~/.config/memoire/pro ] || ln -s "$ICI/services/paperclip/memoire" ~/.config/memoire/pro
vert "Règles rendues dans $D, mémoire liée au dépôt"

# 4. Comptes des agents et jetons d'API, 5. données fictives
bash "$ICI/outils/jetons"
python3 "$ICI/outils/donnees-fictives" "$ICI/donnees"

# 6. Organisation Paperclip « Agence », importée si absente dans le Paperclip de l'agence, agents en pause
#    (CLI paperclipai de la machine, pointée sur le service paperclip)
if [[ " ${SERVICES[*]} " == *" paperclip "* ]]; then
  api="http://127.0.0.1:$(conf paperclip PORT)"
  if ! command -v paperclipai >/dev/null; then
    jaune "Paperclip : CLI paperclipai absente, organisation à importer à la main depuis $ICI/services/paperclip (consignes rendues par rendre.sh)."
  elif attendre "$api/api/health"; then
    if paperclipai company list --api-base "$api" --json 2>/dev/null | jq -e 'any(.[]; .name == "Agence" and .status != "archived")' >/dev/null; then
      vert "Paperclip : organisation Agence déjà présente"
    else
      t=$(mktemp -d); bash "$ICI/services/paperclip/rendre.sh" "$ICI/services/paperclip" "$t"
      rm -rf "$t/compose.yaml" "$t/service.conf" "$t/preparer.sh" "$t/rendre.sh" "$t/regles" "$t/memoire" "$t/memoire.mjs"
      if paperclipai company import "$t" --api-base "$api" --target new --new-company-name Agence --include company,agents,projects --yes >/dev/null; then
        id=$(paperclipai company list --api-base "$api" --json | jq -r '.[] | select(.name == "Agence" and .status != "archived") | .id')
        for a in $(paperclipai agent list --api-base "$api" --company-id "$id" --json | jq -r '.[].id'); do paperclipai agent pause "$a" --api-base "$api" >/dev/null; done
        vert "Paperclip : organisation Agence importée, agents en pause"
      else rouge "Paperclip : import de l'organisation impossible"; fi
      rm -rf "$t"
    fi
    # Fonctions expérimentales de l'instance : discussion avec les agents, décisions, résumés, cartes d'état, espaces isolés
    curl -fs -X PATCH -H 'Content-Type: application/json' -o /dev/null "$api/api/instance/settings/experimental" \
      -d '{"enableAgentChat":true,"enableDecisions":true,"enableSummaries":true,"enableStatusCards":true,"enableIsolatedWorkspaces":true,"enableFirstTaskPlanProposal":true}' \
      && vert "Paperclip : discussion, décisions, résumés et cartes d'état activés" || rouge "Paperclip : fonctions expérimentales non activées"
    jaune "Paperclip : connecter l'abonnement Claude dans les réglages de l'organisation Agence ($api), sinon aucun agent ne tourne."
  fi
fi

# Avec le dépôt installation : page d'accueil, navigateur « Agence » et coffre-outils lisent les service.conf de ce dépôt
if [ -f ~/.config/installation/machine.conf ] && ! grep -q "$ICI/services" ~/.config/installation/machine.conf; then
  jaune "Dépôt installation présent : ajouter DOSSIERS_SERVICES=\"$ICI/services\" à ~/.config/installation/machine.conf pour la page d'accueil, le navigateur « Agence » et coffre-outils."
fi
jaune "À faire à la main : ranger les mots de passe et jetons dans KeePassXC (coffre-outils, dépôt installation)."
