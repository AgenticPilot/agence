# Après chaque démarrage d'Onyx, lu par install.sh : le pare-feu (ufw, entrées refusées par défaut) doit laisser le réseau
# d'Onyx joindre le relais vers Ollama, et rien d'autre. Règle posée à la main une fois (sudo), rappelée tant qu'elle manque.
if command -v ufw >/dev/null && ! sudo -n ufw status 2>/dev/null | grep -q "Onyx vers Ollama"; then
  jaune "onyx : pour qu'Onyx joigne Ollama, lancer une fois : sudo ufw allow from 10.204.0.0/24 to 10.204.0.1 port 11434 proto tcp comment \"Onyx vers Ollama\""
fi
