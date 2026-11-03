# Installation de Matomo sans clic, une fois, par install.sh (variables P, COURRIEL, NOM ; fonctions attendre, compose) :
# Matomo n'a pas de commande d'installation, son assistant web est donc piloté étape par étape avec une session.
local k u=http://127.0.0.1:8030/index.php db
k=$(mktemp); db=$(sed -n 's/^DB_PASSWORD=//p' "$DONNEES/matomo/secrets.env")
etape() {   # etape <code attendu> <action> [champs de formulaire]... : un formulaire accepté redirige (302), refusé il revient (200)
  local c=$1 a=$2; shift 2
  [ "$(curl -s -c "$k" -b "$k" -o /dev/null -w '%{http_code}' "$@" "$u?action=$a&module=Installation")" = "$c" ]
}
base() {   # étape base de données, réessayée le temps que MariaDB démarre (2 minutes au plus)
  local i; for i in $(seq 1 60); do
    etape 302 databaseSetup --data-urlencode host=db --data-urlencode username=matomo --data-urlencode "password=$db" \
      --data-urlencode dbname=matomo --data-urlencode tables_prefix=matomo_ --data-urlencode 'adapter=PDO\MYSQL' \
      --data-urlencode schema=Mariadb --data-urlencode submit=Suivant && return 0
    sleep 2
  done; return 1
}
attendre http://127.0.0.1:8030/ && base \
  && etape 200 tablesCreation \
  && etape 302 setupSuperUser --data-urlencode login=admin --data-urlencode "password=$P" --data-urlencode "password_bis=$P" \
       --data-urlencode "email=$COURRIEL" --data-urlencode submit=Suivant \
  && etape 302 firstWebsiteSetup --data-urlencode 'siteName=Agence (FICTIF)' --data-urlencode "url=http://$NOM" \
       --data-urlencode timezone=Europe/Paris --data-urlencode ecommerce=0 --data-urlencode submit=Suivant \
  && etape 302 finished --data-urlencode do_not_track=1 --data-urlencode anonymise_ip=1 --data-urlencode submit=Suivant \
  && grep -q '^\[database\]' "$DONNEES/matomo/html/config/config.ini.php" \
  && compose matomo exec -T -u www-data app ./console config:set "General.trusted_hosts[]=\"matomo.$DOMAINE\"" >/dev/null
local r=$?; rm -f "$k"; return $r
