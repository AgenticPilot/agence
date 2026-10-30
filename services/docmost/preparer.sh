# Préparation de Docmost avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/docmost)
secrets docmost ADMIN_PASSWORD APP_SECRET:hex64 DB_PASSWORD REDIS_PASSWORD
mkdir -p "$D"/{storage,postgres,redis}
ouvrir "$D/storage"
