# Préparation de Teable avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/teable)
secrets teable ADMIN_PASSWORD DB_PASSWORD REDIS_PASSWORD
mkdir -p "$D"/{assets,postgres,redis}
ouvrir "$D/assets"
