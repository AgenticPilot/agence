# Compte administrateur d'Onyx, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, json) :
# le premier compte inscrit devient administrateur. Onyx refuse les adresses en .local : elles passent en .example.com.
attendre http://127.0.0.1:8050/api/health \
  && json http://127.0.0.1:8050/api/auth/register "{\"email\":\"${COURRIEL/%.local/.example.com}\",\"password\":\"$P\"}"
