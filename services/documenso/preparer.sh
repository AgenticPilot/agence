# Préparation de Documenso avant le démarrage, lue par install.sh : dossiers, secrets et certificat de signature (dans $D, ~/services/documenso).
# Mot de passe administrateur en hexadécimal de 32 caractères : au-delà de 25, Documenso n'exige ni majuscule ni caractère spécial.
secrets documenso ADMIN_PASSWORD:hex32 NEXTAUTH_SECRET:hex64 ENCRYPTION_KEY:hex64 ENCRYPTION_SECONDARY_KEY:hex64 DB_PASSWORD SIGNING_PASSPHRASE
mkdir -p "$D/postgres"
# Certificat auto-signé de dix ans : les PDF signés le portent, les lecteurs le signalent comme non reconnu (agence fictive)
if [ ! -f "$D/cert.p12" ]; then
  k=$(mktemp -d)
  openssl req -x509 -newkey rsa:2048 -nodes -days 3650 -subj "/CN=Agence - signature Documenso" -keyout "$k/cle.pem" -out "$k/cert.pem" 2>/dev/null \
    && openssl pkcs12 -export -inkey "$k/cle.pem" -in "$k/cert.pem" -out "$D/cert.p12" \
         -passout "pass:$(sed -n 's/^SIGNING_PASSPHRASE=//p' "$D/secrets.env")" \
    && chmod 644 "$D/cert.p12"   # lu par l'utilisateur du conteneur ; la racine des données reste en 700
  rm -rf "$k"
fi
