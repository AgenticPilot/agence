# Préparation de Mailpit avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/mailpit).
# Compte de l'interface et de l'API : admin, ADMIN_PASSWORD de secrets.env ; recopié dans ~/.config/mailpit/acces pour la
# commande courriel (et les agents, à qui ce dossier est monté). Le SMTP reste sans compte, sur la machine seulement.
ouvrir "$D"
secrets mailpit ADMIN_PASSWORD
mkdir -p "$HOME/.config/mailpit"
( umask 077; echo "admin:$(sed -n 's/^ADMIN_PASSWORD=//p' "$D/secrets.env")" > "$HOME/.config/mailpit/acces" )
