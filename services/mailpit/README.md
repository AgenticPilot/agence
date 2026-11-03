# mailpit

Boîte mail locale des agents : SMTP sur `127.0.0.1:1025`, rien ne sort vers Internet. Lancé par `install.sh`, sauf s'il est écarté de `AGENCE_SERVICES`.

- Fiche du logiciel : [Mailpit](../../docs/services/mailpit.md)
- Adresse sur Tailscale : `http://mailpit.agence.internal`
- Définition du conteneur : [`compose.yaml`](compose.yaml), lancée par `install.sh mailpit`

[Retour à l'agence](../../README.md)
