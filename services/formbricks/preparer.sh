# Préparation de Formbricks avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/formbricks).
# Pas d'ADMIN_PASSWORD : le premier compte se crée à la première visite, par la page d'installation de Formbricks.
secrets formbricks POSTGRES_PASSWORD NEXTAUTH_SECRET:hex64 ENCRYPTION_KEY:hex64 CRON_SECRET:hex64 HUB_API_KEY:hex64 CUBEJS_API_SECRET:hex64 \
  AUTHZED_DATABASE_PASSWORD AUTHZED_TOKEN:hex64
mkdir -p "$D"/{postgres,redis}
ouvrir "$D/redis"
