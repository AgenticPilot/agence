# Après chaque démarrage d'Onyx, lu par install.sh : le pare-feu (ufw, entrées refusées par défaut) doit laisser le réseau
# d'Onyx joindre les relais vers Ollama et SearXNG, et rien d'autre. Règle posée à la main une fois (sudo), rappelée tant qu'elle manque.
if command -v ufw >/dev/null && ! sudo -n ufw status 2>/dev/null | grep -q "Onyx vers Ollama et SearXNG"; then
  jaune "onyx : pour qu'Onyx joigne Ollama et SearXNG, lancer une fois : sudo ufw allow from 10.204.0.0/24 to 10.204.0.1 port 11434,8888 proto tcp comment \"Onyx vers Ollama et SearXNG\""
fi
# Inscriptions : entrée sur invitation seulement (invite_only_enabled), sauf INSCRIPTIONS=oui, par l'API d'administration
# (session du compte administrateur, adresse en .example.com comme dans compte.sh)
k=$(mktemp)
attendre http://127.0.0.1:8050/api/health \
  && curl -fs -c "$k" -o /dev/null --data-urlencode "username=${COURRIEL/%.local/.example.com}" \
       --data-urlencode "password=$(sed -n 's/^ADMIN_PASSWORD=//p' "$DONNEES/onyx/secrets.env")" http://127.0.0.1:8050/api/auth/login \
  && curl -fs -b "$k" -o /dev/null -H 'Content-Type: application/json' -X PATCH -d "{\"invite_only_enabled\":$INSCRIPTIONS_FERMEES}" \
       http://127.0.0.1:8050/api/admin/settings \
  && vert "onyx : inscriptions $([ "$INSCRIPTIONS_FERMEES" = true ] && echo "sur invitation seulement" || echo ouvertes)" \
  || rouge "onyx : inscriptions non réglées (Administration > Réglages, à la main)"
rm -f "$k"
