# shellcheck shell=bash
# Fonctions communes : messages, secrets, docker compose, service.conf, attente, appels JSON, comptes.
# Chargé par install.sh (source) : utilise ses variables (ICI, DONNEES, NOM, COURRIEL, SERVICES…).

vert()  { printf '\033[1;32m%s\033[0m\n' "$*"; }
jaune() { printf '\033[1;33m%s\033[0m\n' "$*"; }
rouge() { printf '\033[1;31m%s\033[0m\n' "$*"; }
gen()   { tr -dc 'A-Za-z0-9' </dev/urandom | head -c 24; }
hex()   { tr -dc 'a-f0-9' </dev/urandom | head -c "$1"; }   # clés de chiffrement à longueur imposée

# Variables communes aux compose.yaml de l'agence, dans un fichier à elle (celui d'installation n'est jamais touché)
ecrire_commun() {
  mkdir -p "$DONNEES" && chmod 700 "$DONNEES"
  printf 'DONNEES=%s\nMAISON=%s\nCOURRIEL=%s\nNOM=%s\nDOMAINE=%s\nPUID=%s\nPGID=%s\nINSCRIPTION_PENPOT=%s\nINSCRIPTIONS_OUVERTES=%s\nINSCRIPTIONS_FERMEES=%s\n' \
    "$DONNEES" "$HOME" "$COURRIEL" "$NOM" "$DOMAINE" "$(id -u)" "$(id -g)" "$INSCRIPTION_PENPOT" "$INSCRIPTIONS_OUVERTES" "$INSCRIPTIONS_FERMEES" > "$COMMUN"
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
# Docker sans sudo quand le compte a accès au démon (groupe docker) : install.sh tourne alors aussi sans terminal ; sudo sinon
docker_() { if docker info >/dev/null 2>&1; then docker "$@"; else sudo docker "$@"; fi; }
compose() {   # compose <service> <arguments de docker compose>...
  local s=$1; shift
  printf 'ECOUTE=%s\n' "$(ecoute "$s")" > "$DONNEES/$s/ecoute.env"   # port des conteneurs (lib/demande.sh)
  docker_ compose -p "$s" -f "$ICI/services/$s/compose.yaml" --env-file "$COMMUN" --env-file "$DONNEES/$s/secrets.env" \
    --env-file "$DONNEES/$s/ecoute.env" "$@"
}
conf() { ( set +u; . "$ICI/services/$1/service.conf" 2>/dev/null; eval "printf '%s' \"\${$2:-}\"" ); }   # conf <service> <VARIABLE>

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
