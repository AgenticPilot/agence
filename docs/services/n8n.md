# n8n

<img src="logos/n8n.jpg" width="32" alt=""> Site officiel : [n8n.io](https://n8n.io)

## Ce que c'est

Automatisation de flux, alternative auto-hébergeable à Zapier ou Make : un flux part d'un déclencheur (webhook, horaire, événement d'un outil) et enchaîne des nœuds (requête HTTP, transformation, condition, appel d'un LLM). Licence « Sustainable Use » : libre d'usage interne, pas de revente du service.

Interface en anglais : n8n 2.45 ne livre que l'anglais et l'espagnol.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:5678` |
| Autres machines, téléphone (Tailscale) | `http://n8n.agence.internal` |

Compte propriétaire créé à l'installation : `COURRIEL` de `agence.conf` (`admin@outils.local` par défaut), mot de passe `ADMIN_PASSWORD` de `~/services/n8n/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Pas d'inscription publique : les autres comptes entrent sur invitation. Mails (invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md), en `127.0.0.1:1025`.

Les webhooks sont servis sur `http://n8n.agence.internal/webhook/<chemin>` : un outil de l'agence (Forgejo, Teable, GlitchTip) peut y envoyer ses événements.

## Workflows de l'agence

Quatre workflows versionnés dans [`services/n8n/flux/`](../../services/n8n/flux/), importés **inactifs** par `python3 services/n8n/flux.py` (identifiants Teable, Mattermost et Laya créés depuis les jetons existants, gabarits remplacés par les identifiants de l'installation). Les activer dans n8n après relecture. `--remplacer` réécrit ceux déjà présents depuis leur fichier.

| Workflow | Déclencheur | Ce qu'il fait |
|---|---|---|
| Point du matin de l'agence | lundi au vendredi, 8 h 30 | tickets Teable et tâches Paperclip, rédigés en quelques lignes par un modèle Ollama local (`ministral-3:8b` par défaut), postés dans Town Square de Mattermost. Sans Ollama, les faits bruts sont postés |
| Veille des runs d'agents en échec | toutes les 15 minutes | runs Paperclip en échec non encore signalés, regroupés par agent et par erreur, postés dans Mattermost |
| Tri des nouveaux tickets (Laya) | toutes les 30 minutes | tickets « À faire » sans assigné : Laya propose l'agent (avec sa confiance), l'urgence et si le ticket est assez précis. Proposition seulement, rien n'est écrit dans Teable |
| Erreur GlitchTip vers ticket | webhook `http://n8n.agence.internal/webhook/glitchtip` | une alerte GlitchTip crée un ticket Teable priorité haute pour le client du projet, et le signale dans Mattermost. À brancher dans GlitchTip : *Paramètres du projet*, *Alertes*, webhook vers cette adresse |

Les tests à la main passent par *Exécuter le workflow* dans l'éditeur.

## Installé comment

[`services/n8n/compose.yaml`](../../services/n8n/compose.yaml), lancé par `install.sh` de ce dépôt : image `n8nio/n8n` figée sur la version stable, base SQLite dans le dossier de données, télémétrie et notifications de version coupées. Réseau de la machine (écoute en 127.0.0.1) : les workflows joignent Paperclip, Teable, Mattermost, Laya et Ollama en `127.0.0.1`, comme les agents. `ENCRYPTION_KEY` chiffre les identifiants enregistrés dans n8n : la perdre rend ces identifiants illisibles.

## Où sont les données

`~/services/n8n/data` (base SQLite, flux, identifiants chiffrés) et `secrets.env`. Inclus dans la sauvegarde restic.

## Le retirer

`bash install.sh --arreter n8n`, `docker compose -p n8n -f services/n8n/compose.yaml down`, `tailscale serve --http=5678 off`, puis supprimer `~/services/n8n`.

## Liés

- Peut relier : [Teable](teable.md), [Forgejo](forgejo.md), [Mattermost](mattermost.md), [GlitchTip](glitchtip.md)

[Retour à l'agence](../../README.md)
