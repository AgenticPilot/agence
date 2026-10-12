# Préparation de Mattermost avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/mattermost)
secrets mattermost ADMIN_PASSWORD DB_PASSWORD
mkdir -p "$D"/{config,data,logs,plugins,client-plugins,bleve-indexes,postgres}
ouvrir "$D"/{config,data,logs,plugins,client-plugins,bleve-indexes}
