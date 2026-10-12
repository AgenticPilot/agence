# Compte administrateur de Penpot, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, compose).
# Par la commande d'administration du serveur (serveur PREPL interne, activé dans compose.yaml).
attendre http://127.0.0.1:9001/api/rpc/command/get-profile \
  && compose penpot exec -T penpot-backend ./manage.py create-profile -e "$COURRIEL" -n Humain -p "$P" --skip-tutorial --skip-walkthrough >/dev/null
