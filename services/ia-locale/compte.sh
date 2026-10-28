# Compte administrateur d'Open WebUI, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, json) :
# le premier compte inscrit devient administrateur.
attendre http://127.0.0.1:8090/health \
  && json http://127.0.0.1:8090/api/v1/auths/signup "{\"name\":\"Admin\",\"email\":\"$COURRIEL\",\"password\":\"$P\"}"
