# Préparation de code-server avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/code-server)
secrets code-server ADMIN_PASSWORD
mkdir -p "$D/config" "$D/local" "$D/continue" "$D/local/share/code-server/User"
# Assistant de code : modèles Ollama de la machine, écrits une fois (une modification à la main est gardée)
[ -f "$D/continue/config.yaml" ] || cp "$ICI/services/code-server/continue.yaml" "$D/continue/config.yaml"
[ -f "$D/local/share/code-server/User/settings.json" ] || echo '{ "continue.telemetryEnabled": false }' > "$D/local/share/code-server/User/settings.json"
