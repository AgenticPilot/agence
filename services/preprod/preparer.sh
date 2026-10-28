# Préparation des préprods, lue par install.sh : mot de passe du compte preprod, haché pour Caddy (auth.caddy, réécrit
# s'il manque), dossiers des sites et de la page d'accueil des préprods.
secrets preprod ADMIN_PASSWORD
mkdir -p "$D"/{sites,accueil,caddy}
if [ ! -s "$D/auth.caddy" ]; then
  P=$(sed -n 's/^ADMIN_PASSWORD=//p' "$D/secrets.env")
  h=$(docker_ run --rm caddy:2.11.7-alpine caddy hash-password --plaintext "$P")
  printf '(auth) {\n\tbasic_auth {\n\t\tpreprod %s\n\t}\n}\n' "$h" > "$D/auth.caddy"
fi
[ -f "$D/accueil/index.html" ] || echo '<!doctype html><meta charset="utf-8"><title>Préprods</title><p>Aucune préprod.</p>' > "$D/accueil/index.html"
