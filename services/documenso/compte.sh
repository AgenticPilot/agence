# Compte administrateur de Documenso, créé une fois par install.sh (variables P, COURRIEL, NOM ; fonctions attendre, compose).
# Inscription par l'API (l'en-tête Origin est exigé par la protection CSRF), puis adresse marquée vérifiée et rôle ADMIN posés
# en base : le lien de vérification envoyé à Mailpit est sans objet pour ce compte.
attendre http://127.0.0.1:8105/api/health \
  && curl -fs -o /dev/null -H 'Content-Type: application/json' -H "Origin: http://documenso.$DOMAINE" \
       -d "{\"name\":\"Humain\",\"email\":\"$COURRIEL\",\"password\":\"$P\"}" http://127.0.0.1:8105/api/auth/email-password/signup \
  && compose documenso exec -T db psql -q -U documenso -d documenso \
       -c "update \"User\" set \"emailVerified\" = now(), roles = '{ADMIN,USER}' where email = '$COURRIEL'"
