# Compte administrateur de Mattermost et équipe « agence », créés une fois par install.sh
# (variables P, COURRIEL ; fonctions attendre, compose), par l'administration locale (mmctl --local).
attendre http://127.0.0.1:8065/api/v4/system/ping && {
  compose mattermost exec -T app mmctl --local user create --email "$COURRIEL" --username admin --password "$P" --system-admin >/dev/null
  compose mattermost exec -T app mmctl --local team create --name agence --display-name Agence >/dev/null
  compose mattermost exec -T app mmctl --local team users add agence admin >/dev/null; }
