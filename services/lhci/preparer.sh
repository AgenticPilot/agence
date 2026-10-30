# Préparation de Lighthouse CI avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/lhci).
# Compte de l'interface et de l'API : agence, ADMIN_PASSWORD de secrets.env (authentification basique du serveur).
secrets lhci ADMIN_PASSWORD
mkdir -p "$D/data"
ouvrir "$D/data"
