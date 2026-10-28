# Compte propriétaire de n8n, créé une fois par install.sh (variables P, COURRIEL ; fonctions attendre, json).
# Constaté au premier lancement : l'appel a réussi sans que le propriétaire soit enregistré. La création n'est donc tenue pour faite que si n8n ne propose plus son écran de configuration.
attendre http://127.0.0.1:5678/healthz \
  && json http://127.0.0.1:5678/rest/owner/setup "{\"email\":\"$COURRIEL\",\"firstName\":\"Admin\",\"lastName\":\"Agence\",\"password\":\"$P\"}" \
  && curl -fs http://127.0.0.1:5678/rest/settings | grep -q '"showSetupOnFirstLoad":false'
