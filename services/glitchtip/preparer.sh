# Préparation de GlitchTip avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/glitchtip)
secrets glitchtip ADMIN_PASSWORD SECRET_KEY DB_PASSWORD
mkdir -p "$D/postgres" "$D/uploads"
ouvrir "$D/uploads"
