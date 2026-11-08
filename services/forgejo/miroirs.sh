#!/usr/bin/env bash
# Forgejo : compte administrateur et miroirs des dépôts GitHub. Lancé par install.sh (apres.sh de Forgejo), relançable sans risque.
#   - compte « agence » (Forgejo réserve « admin »), mot de passe ADMIN_PASSWORD de <données>/forgejo/secrets.env (généré à l'installation)
#   - un miroir privé par dépôt de MIROIRS_GITHUB (machine.conf), resynchronisé toutes les 8 heures
#   - les dépôts modèles (« template ») publics du compte GitHub, copiés de même et marqués modèles dans Forgejo :
#     « Nouveau dépôt », choisir un modèle
#   - accès aux dépôts privés : jeton GitHub en lecture seule GITHUB_MIROIR_TOKEN, à ajouter à la main dans secrets.env
#     (github.com/settings/personal-access-tokens, jeton « fine-grained », Contents : Read-only, sur ces dépôts seulement)
set -uo pipefail
DONNEES="$1"; GH="$2"; shift 2
SECRETS="$DONNEES/forgejo/secrets.env"
# shellcheck disable=SC1090
. "$SECRETS"
URL=http://127.0.0.1:3030
ADMIN=agence
vert()  { printf '\033[1;32m%s\033[0m\n' "$*"; }
jaune() { printf '\033[1;33m%s\033[0m\n' "$*"; }
rouge() { printf '\033[1;31m%s\033[0m\n' "$*"; }
# sudo seulement si l'utilisateur n'a pas accès à Docker (même règle que lib/commun.sh)
docker_() { if docker info >/dev/null 2>&1; then docker "$@"; else sudo docker "$@"; fi; }

for _ in $(seq 1 60); do curl -fs "$URL/api/healthz" >/dev/null && break; sleep 2; done
curl -fs "$URL/api/healthz" >/dev/null || { rouge "Forgejo ne répond pas sur $URL."; exit 1; }

# Compte administrateur, créé une seule fois (l'outil forgejo doit tourner sous l'utilisateur git du conteneur)
if ! docker_ exec -u git forgejo forgejo admin user list --admin | awk 'NR>1 {print $2}' | grep -qx "$ADMIN"; then
  docker_ exec -u git forgejo forgejo admin user create --admin --username "$ADMIN" \
    --password "$ADMIN_PASSWORD" --email "${COURRIEL:-$ADMIN@forgejo.local}" --must-change-password=false >/dev/null \
    && vert "Forgejo : compte $ADMIN créé" || { rouge "Forgejo : création du compte $ADMIN impossible."; exit 1; }
fi

# Sans jeton, seuls les dépôts publics se copient
[ -n "${GITHUB_MIROIR_TOKEN:-}" ] || {
  jaune "Forgejo : pas de GITHUB_MIROIR_TOKEN dans $SECRETS, seuls les dépôts publics seront copiés."
  jaune "  Jeton GitHub « fine-grained », Contents : Read-only sur les dépôts à copier, puis : echo 'GITHUB_MIROIR_TOKEN=…' >> $SECRETS"; }

# Dépôts modèles publics du compte GitHub, ajoutés à la liste (une requête à l'API GitHub, limitée à 60 par heure sans jeton)
liste=$(curl -fs -m 30 "https://api.github.com/users/$GH/repos?per_page=100") \
  || jaune "Forgejo : liste des dépôts modèles de GitHub indisponible (limite de l'API atteinte ?), modèles non copiés cette fois"
read -r -a MODELES <<< "$(python3 -c 'import json,sys; print(" ".join(r["name"] for r in json.load(sys.stdin) if r["is_template"]))' <<< "${liste:-[]}" 2>/dev/null)"
modele() { [[ " ${MODELES[*]} " == *" $1 "* ]]; }
marquer() { modele "$1" && curl -fs -o /dev/null -u "$ADMIN:$ADMIN_PASSWORD" -H 'Content-Type: application/json' -X PATCH \
  -d '{"template":true}' "$URL/api/v1/repos/$ADMIN/$1" && vert "Miroir $1 : marqué modèle"; }

for depot in $(printf '%s\n' "$@" "${MODELES[@]}" | awk 'NF && !vu[$0]++'); do
  if curl -fs -u "$ADMIN:$ADMIN_PASSWORD" "$URL/api/v1/repos/$ADMIN/$depot" >/dev/null; then
    vert "Miroir $depot : déjà là"; marquer "$depot"; continue
  fi
  # Sans jeton, un dépôt privé ne se copie pas, et Forgejo peut rester bloqué à l'attendre : il est sauté
  if [ -z "${GITHUB_MIROIR_TOKEN:-}" ] && ! GIT_TERMINAL_PROMPT=0 timeout 30 git -c credential.helper= ls-remote -q "https://github.com/$GH/$depot.git" HEAD >/dev/null 2>&1; then
    jaune "Miroir $depot : sauté (dépôt privé ou absent, sans jeton)"; continue
  fi
  corps=$(printf '{"clone_addr":"https://github.com/%s/%s.git","repo_name":"%s","repo_owner":"%s","service":"git","mirror":true,"mirror_interval":"8h","private":true%s}' \
    "$GH" "$depot" "$depot" "$ADMIN" "${GITHUB_MIROIR_TOKEN:+,\"auth_username\":\"x-access-token\",\"auth_password\":\"$GITHUB_MIROIR_TOKEN\"}")
  # Copie git simple (service « git ») : le code seul, sans passer par l'API GitHub et sa limite de requêtes ;
  # corps sur l'entrée standard : le jeton n'apparaît pas dans la liste des processus
  if printf '%s' "$corps" | curl -fs -m 900 -u "$ADMIN:$ADMIN_PASSWORD" -H 'Content-Type: application/json' -d @- "$URL/api/v1/repos/migrate" >/dev/null; then
    vert "Miroir $depot : créé"; marquer "$depot"
  else
    rouge "Miroir $depot : échec (dépôt privé sans jeton, ou jeton sans accès ?)"
    # Un miroir raté laisse un dépôt vide, qui passerait ensuite pour « déjà là »
    curl -fs -o /dev/null -u "$ADMIN:$ADMIN_PASSWORD" -X DELETE "$URL/api/v1/repos/$ADMIN/$depot"
  fi
done
