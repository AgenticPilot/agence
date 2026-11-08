# preprod

Caddy devant les préprods des sites des clients : une préprod par dépôt client de Forgejo, à son nom, protégée par mot de passe. Construites et relancées à chaque push sur la branche principale par la commande [`preprod`](../../docs/outils/preprod.md). Lancé par `install.sh`, sauf s'il est écarté de `AGENCE_SERVICES`.

- Fiche du logiciel : [Caddy](../../docs/services/preprod.md)
- Adresse sur Tailscale : `http://preprods.agence.internal` (liste des préprods ; l'ancien `http://preprod.agence.internal` y redirige), puis `http://<slug>.preprod.agence.internal` pour chaque préprod
- Définition du conteneur : [`compose.yaml`](compose.yaml), lancée par `install.sh preprod`

[Retour à l'agence](../../README.md)
