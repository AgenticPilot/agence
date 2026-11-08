# Après chaque démarrage de Matomo, lu par install.sh (fonction compose) : mails (rapports programmés, réinitialisation du mot de
# passe) envoyés au Mailpit de l'agence, sur son réseau Docker. Sans effet sur un réglage déjà en place.
compose matomo exec -T -u www-data app ./console config:set 'mail.transport="smtp"' 'mail.host="mailpit-app-1"' 'mail.port="1025"' \
  'mail.encryption=""' 'General.noreply_email_address="audience@outils.local"' >/dev/null \
  || jaune "matomo : envoi des mails non réglé (Matomo pas encore installé ?)"
