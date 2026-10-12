# courriel

## Ce que c'est

Boîte mail locale des agents Paperclip, dans [Mailpit](../services/mailpit.md) : envoyer, lister sa boîte, lire, répondre. Chaque agent a son adresse `<identifiant>@agents.local`, moi `humain@agents.local`. Rien ne sort vers Internet : seules les adresses `@agents.local` sont acceptées, et Mailpit n'a aucun relais. Un message pour un client est un brouillon qui m'est adressé, je l'envoie moi-même. `courriel aide` liste les commandes.

## Installé comment

Script maison en Python, sans dépendance, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Pas de jeton : Mailpit n'écoute que sur la machine et sur le réseau privé Tailscale.

## Où sont les fichiers

`~/.local/bin/courriel`. Mailpit par défaut sur `127.0.0.1` (SMTP 1025, API 8025), une autre machine par `MAILPIT_URL` et `MAILPIT_SMTP_HOTE`.

## Le retirer

Supprimer la commande.

## Liés

- Écrit et lit dans : [Mailpit](../services/mailpit.md)
- Voir aussi : [ticket](ticket.md) et [temps](temps.md), les autres outils des agents
- Tourne avec : Python (dépôt installation, `logiciels/developpement/python.md`)

[Retour à l'agence](../../README.md)
