# Mailpit

<img src="logos/mailpit.png" width="32" alt=""> Site officiel : [mailpit.axllent.org](https://mailpit.axllent.org)

## Ce que c'est

Serveur de mail de test, libre (MIT) : il reçoit tout ce qu'on lui envoie en SMTP, le garde, et le montre dans une interface web et par une API (lister, chercher, lire). Ici, c'est la boîte mail locale des agents : ils « envoient » des mails, qui restent sur la machine, et je les lis dans l'interface. Rien ne part vers Internet : le relais n'est actif que si `MP_SMTP_RELAY_HOST` est configuré, et il ne l'est pas.

## Accès

| Depuis | Adresse |
|---|---|
| La machine qui l'héberge | SMTP `127.0.0.1:1025`, interface `http://localhost:8025` |
| Les autres appareils (Tailscale) | interface `http://mailpit.agence.internal` |

Compte de l'interface et de l'API : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/mailpit/secrets.env`, rangé dans KeePassXC par `coffre-outils` (et recopié dans `~/.config/mailpit/acces` pour la commande `courriel`). Le SMTP n'a pas de compte : il n'écoute que sur la machine. Les agents écrivent à n'importe quelle adresse, par exemple `veilleur@agents.local`, et lisent les messages qui leur sont adressés par l'API ([documentation](https://mailpit.axllent.org/docs/api-v1/)).

## Installé comment

[`services/mailpit/compose.yaml`](../../services/mailpit/compose.yaml), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `axllent/mailpit` en version figée. Ports publiés sur la machine seulement, l'interface ensuite sur Tailscale par `tailscale serve`.

## Où sont les données

`~/services/mailpit/mailpit.db`, les 5 000 derniers messages au plus (`MP_MAX_MESSAGES`). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/mailpit/compose.yaml` ([versions](https://github.com/axllent/mailpit/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh mailpit`.

## Le retirer

`sudo docker compose -p mailpit -f services/mailpit/compose.yaml down`, puis supprimer `~/services/mailpit`, la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8025 off`.

## Liés

- [Dolibarr](dolibarr.md) : peut envoyer ses mails de test vers Mailpit
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
