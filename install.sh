#!/usr/bin/env bash
# Installation de l'agence, autonome : il suffit de Docker (et de Tailscale pour joindre les outils depuis d'autres appareils).
# Usage : bash install.sh                 tout : services, comptes, commandes, règles, jetons, données, organisation Paperclip
#         bash install.sh kimai teable    seulement ces services (et leur compte)
#         bash install.sh --verifier      valide chaque compose.yaml sans rien lancer
#         bash install.sh --arreter s…    arrête ces services ; --demarrer s… les relance (et attend qu'ils répondent) ;
#                                         --etat : état de chaque service
# Réglages : ~/.config/agence/agence.conf (modèle : agence.conf.exemple), créé au premier lancement. Le machine.conf du dépôt
# installation est lu avant s'il existe (nom de la machine, dossier des données…), agence.conf a le dernier mot.
# Relançable sans risque : un compte, un jeton ou une donnée qui existe est gardé.
set -uo pipefail
ICI=$(cd "$(dirname "$0")" && pwd)
CONF=~/.config/agence/agence.conf
LIB="$ICI/lib"
# shellcheck source=/dev/null
for f in commun demande paperclip; do . "$LIB/$f.sh"; done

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
NOM="${NOM_MACHINE:-localhost}"; DOMAINE="${DOMAINE:-agence.internal}"; COURRIEL="${COURRIEL:-admin@outils.local}"
GH="${GITHUB_COMPTE:-}"; read -r -a MIROIRS <<< "${MIROIRS_GITHUB:-}"
# Inscriptions publiques des services (INSCRIPTIONS=oui les ouvre), sous les formes qu'attendent leurs compose.yaml
if [ "${INSCRIPTIONS:-non}" = oui ]; then INSCRIPTION_PENPOT=enable-registration; INSCRIPTIONS_OUVERTES=true; INSCRIPTIONS_FERMEES=false
else INSCRIPTION_PENPOT=disable-registration; INSCRIPTIONS_OUVERTES=false; INSCRIPTIONS_FERMEES=true; fi
mapfile -t TOUS < <(cd "$ICI/services" && ls -d */ | tr -d /)
read -r -a SERVICES <<< "${AGENCE_SERVICES:-${TOUS[*]}}"
# Mailpit d'abord : les services qui envoient des mails rejoignent son réseau Docker (mailpit_default), qui doit exister
if [[ " ${SERVICES[*]} " == *" mailpit "* ]]; then mapfile -t SERVICES < <(printf '%s\n' mailpit "${SERVICES[@]}" | awk '!vu[$0]++'); fi

MODE=installer
case "${1:-}" in --verifier|--arreter|--demarrer|--etat) MODE=${1#--}; shift ;; esac
case $MODE in arreter|demarrer) [ $# -gt 0 ] || { rouge "Préciser les services : install.sh --$MODE kimai teable"; exit 1; } ;; esac
PARTIEL=""; [ $# -gt 0 ] && { SERVICES=("$@"); PARTIEL=1; }
COMMUN="$DONNEES/agence.env"   # variables communes aux compose.yaml de l'agence, écrites par ecrire_commun


if [ "$MODE" = verifier ]; then
  DONNEES=$(mktemp -d); COMMUN="$DONNEES/agence.env"; ecrire_commun; e=0
  for s in "${TOUS[@]}"; do
    mkdir -p "$DONNEES/$s"; printf '%s=x\n' ADMIN_PASSWORD DB_PASSWORD DB_ROOT_PASSWORD SECRET_KEY PENPOT_SECRET_KEY REDIS_PASSWORD APP_SECRET INSTANCE_ID BETTER_AUTH_SECRET ENCRYPTION_KEY USER_AUTH_SECRET OPENSEARCH_PASSWORD API_KEY OPENROUTER_API_KEY > "$DONNEES/$s/secrets.env"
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
      demarrer) compose "$s" start >/dev/null 2>&1 && pret "$s" && vert "$s relancé" || { rouge "$s : relance impossible"; e=1; } ;;
      etat)
        n=$(compose "$s" ps --status running -q 2>/dev/null | wc -l); t=$(compose "$s" ps -a -q 2>/dev/null | wc -l)
        if [ "$t" -eq 0 ]; then jaune "$s : aucun conteneur"; elif [ "$n" -eq "$t" ]; then vert "$s : en marche ($n/$t)"
        elif [ "$n" -eq 0 ] && [ "$(conf "$s" DEMANDE)" = oui ]; then vert "$s : en veille, réveillé à la première connexion"
        else rouge "$s : $n/$t conteneurs en marche"; fi ;;
    esac
  done
  exit "${e:-0}"
fi


# 1. Services, avec leur préparation (dossiers, secrets), leur compte et ce qui suit chaque démarrage
for s in "${SERVICES[@]}"; do
  [ -f "$ICI/services/$s/compose.yaml" ] || { rouge "Service inconnu : $s"; continue; }
  D="$DONNEES/$s"; mkdir -p "$D"; touch "$D/secrets.env"
  # shellcheck disable=SC1090
  [ -f "$ICI/services/$s/preparer.sh" ] && . "$ICI/services/$s/preparer.sh"
  compose "$s" up -d && vert "$s démarré" && veille "$s" && compte "$s"
  # shellcheck disable=SC1090
  [ -f "$ICI/services/$s/apres.sh" ] && . "$ICI/services/$s/apres.sh"
done

# Publication sur le réseau Tailscale seulement, en HTTP (Tailscale chiffre déjà le trafic), même port qu'en local.
# Si l'aiguilleur du dépôt installation tourne sur la machine, c'est lui qui publie : http://<service>.$DOMAINE, sans port.
if [ -f "$DONNEES/aiguilleur/Caddyfile" ]; then
  vert "Outils publiés par l'aiguilleur du dépôt installation : http://<service>.$DOMAINE"
elif command -v tailscale >/dev/null && tailscale status >/dev/null 2>&1; then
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

# 3. Règles de l'organisation, mémoire liée au dépôt
regles_paperclip

# 4. Comptes des agents et jetons d'API, 5. données fictives
bash "$ICI/outils/jetons"
python3 "$ICI/outils/donnees-fictives" "$ICI/donnees"

# 6. Organisation Paperclip « Agence », si le service paperclip est installé ; aiguillage des tickets Teable vers Paperclip
#    et relevé des temps des agents (minuteur systemd utilisateur, toutes les 5 minutes)
if [[ " ${SERVICES[*]} " == *" paperclip "* ]]; then
  organisation_agence
  bash "$ICI/outils/aiguillage" --installer
  python3 "$ICI/outils/vues-clients" >/dev/null && vert "Teable : vues partagées des clients à jour (vues-clients --liste)"
fi

# Avec le dépôt installation : page d'accueil, navigateur « Agence » et coffre-outils lisent les service.conf de ce dépôt
if [ -f ~/.config/installation/machine.conf ] && ! grep -q "$ICI/services" ~/.config/installation/machine.conf; then
  jaune "Dépôt installation présent : ajouter DOSSIERS_SERVICES=\"$ICI/services\" à ~/.config/installation/machine.conf pour la page d'accueil, le navigateur « Agence » et coffre-outils."
fi
jaune "À faire à la main : ranger les mots de passe et jetons dans KeePassXC (coffre-outils, dépôt installation)."
