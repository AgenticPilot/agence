# Préparation de Penpot avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/penpot)
secrets penpot ADMIN_PASSWORD PENPOT_SECRET_KEY:hex64 DB_PASSWORD
mkdir -p "$D/assets" "$D/postgres"
ouvrir "$D/assets"
