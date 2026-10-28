# Préparation de n8n avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/n8n)
# n8n exige un chiffre et une majuscule dans le mot de passe : suffixe ajouté au mot de passe généré.
grep -qs '^ADMIN_PASSWORD=' "$D/secrets.env" || echo "ADMIN_PASSWORD=$(gen)A1" >> "$D/secrets.env"
secrets n8n ENCRYPTION_KEY
mkdir -p "$D/data"
ouvrir "$D/data"
