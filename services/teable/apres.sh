# Après chaque démarrage de Teable, lu par install.sh (variables DONNEES, COURRIEL, INSCRIPTIONS_FERMEES ; fonctions attendre) :
# inscriptions fermées aux autres comptes, sauf INSCRIPTIONS=oui, par l'API d'administration (session du compte administrateur).
k=$(mktemp)
attendre http://127.0.0.1:8040/health \
  && curl -fs -c "$k" -o /dev/null -H 'Content-Type: application/json' \
       -d "{\"email\":\"$COURRIEL\",\"password\":\"$(sed -n 's/^ADMIN_PASSWORD=//p' "$DONNEES/teable/secrets.env")\"}" http://127.0.0.1:8040/api/auth/signin \
  && curl -fs -b "$k" -o /dev/null -H 'Content-Type: application/json' -X PATCH -d "{\"disallowSignUp\":$INSCRIPTIONS_FERMEES}" http://127.0.0.1:8040/api/admin/setting \
  && vert "teable : inscriptions $([ "$INSCRIPTIONS_FERMEES" = true ] && echo fermées || echo ouvertes)" \
  || rouge "teable : inscriptions non réglées (Administration > Réglages, à la main)"
rm -f "$k"
