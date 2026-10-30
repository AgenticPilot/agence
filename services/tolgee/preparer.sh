# Préparation de Tolgee avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/tolgee)
secrets tolgee ADMIN_PASSWORD JWT_SECRET:hex64 DB_PASSWORD
mkdir -p "$D"/{data,postgres}
ouvrir "$D/data"
