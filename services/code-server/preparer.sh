# Préparation de code-server avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/code-server)
secrets code-server ADMIN_PASSWORD
mkdir -p "$D/config" "$D/local"
