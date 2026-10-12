# Compte administrateur de Teable, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, compose).
# Inscription (qui ouvre aussi la session), puis inscriptions fermées aux autres comptes.
local k; k=$(mktemp)
attendre http://127.0.0.1:8040/health \
  && curl -fs -c "$k" -o /dev/null -H 'Content-Type: application/json' -d "{\"email\":\"$COURRIEL\",\"password\":\"$P\"}" http://127.0.0.1:8040/api/auth/signup \
  && curl -fs -b "$k" -o /dev/null -H 'Content-Type: application/json' -X PATCH -d '{"disallowSignUp":true}' http://127.0.0.1:8040/api/admin/setting
r=$?; rm -f "$k"; return $r
