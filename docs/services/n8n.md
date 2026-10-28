# n8n

<img src="logos/n8n.jpg" width="32" alt=""> Site officiel : [n8n.io](https://n8n.io)

## Ce que c'est

Automatisation de flux, alternative auto-hébergeable à Zapier ou Make : un flux part d'un déclencheur (webhook, horaire, événement d'un outil) et enchaîne des nœuds (requête HTTP, transformation, condition, appel d'un LLM). Licence « Sustainable Use » : libre d'usage interne, pas de revente du service.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:5678` |
| Autres machines, téléphone (Tailscale) | `http://<machine>:5678` |

Compte propriétaire créé à l'installation : `COURRIEL` de `agence.conf` (`admin@outils.local` par défaut), mot de passe `ADMIN_PASSWORD` de `~/services/n8n/secrets.env`, rangé dans KeePassXC par `coffre-outils`.

Les webhooks sont servis sur `http://<machine>:5678/webhook/<chemin>` : un outil de l'agence (Forgejo, Teable, GlitchTip) peut y envoyer ses événements.

## Installé comment

[`services/n8n/compose.yaml`](../../services/n8n/compose.yaml), lancé par `install.sh` de ce dépôt : image `n8nio/n8n` figée sur la version stable, base SQLite dans le dossier de données, télémétrie et notifications de version coupées. `ENCRYPTION_KEY` chiffre les identifiants enregistrés dans n8n : la perdre rend ces identifiants illisibles.

## Où sont les données

`~/services/n8n/data` (base SQLite, flux, identifiants chiffrés) et `secrets.env`. Inclus dans la sauvegarde restic.

## Le retirer

`bash install.sh --arreter n8n`, `docker compose -p n8n -f services/n8n/compose.yaml down`, `tailscale serve --http=5678 off`, puis supprimer `~/services/n8n`.

## Liés

- Peut relier : [Teable](teable.md), [Forgejo](forgejo.md), [Mattermost](mattermost.md), [GlitchTip](glitchtip.md)

[Retour à l'agence](../../README.md)
