# Compte administrateur de Teable, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, compose).
# Le premier compte inscrit devient administrateur ; les inscriptions suivantes sont réglées par apres.sh.
attendre http://127.0.0.1:8040/health \
  && curl -fs -o /dev/null -H 'Content-Type: application/json' -d "{\"email\":\"$COURRIEL\",\"password\":\"$P\"}" http://127.0.0.1:8040/api/auth/signup
