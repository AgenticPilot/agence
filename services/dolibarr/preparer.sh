# Préparation de Dolibarr avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/dolibarr)
secrets dolibarr ADMIN_PASSWORD DB_PASSWORD DB_ROOT_PASSWORD INSTANCE_ID:hex32
mkdir -p "$D"/{documents,custom,db}
