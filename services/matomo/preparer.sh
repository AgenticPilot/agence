# Préparation de Matomo avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/matomo)
secrets matomo ADMIN_PASSWORD DB_PASSWORD DB_ROOT_PASSWORD
mkdir -p "$D"/{html,db}
