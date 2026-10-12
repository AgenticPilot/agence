# Préparation de Kimai avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/kimai)
secrets kimai ADMIN_PASSWORD APP_SECRET:hex64 DB_PASSWORD DB_ROOT_PASSWORD
mkdir -p "$D"/{data,plugins,mysql}
ouvrir "$D/data" "$D/plugins"
