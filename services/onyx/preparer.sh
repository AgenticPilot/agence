# Préparation d'Onyx avant le démarrage, lue par install.sh : dossiers et secrets (dans $D, ~/services/onyx)
# OpenSearch exige majuscule, chiffre et caractère spécial dans le mot de passe : suffixe ajouté au mot de passe généré.
grep -qs '^OPENSEARCH_PASSWORD=' "$D/secrets.env" || echo "OPENSEARCH_PASSWORD=$(gen)Aa1-" >> "$D/secrets.env"
secrets onyx ADMIN_PASSWORD DB_PASSWORD USER_AUTH_SECRET:hex64
mkdir -p "$D"/{postgres,opensearch,file-system,modeles-inference,modeles-indexation}
ouvrir "$D"/{opensearch,file-system,modeles-inference,modeles-indexation}
