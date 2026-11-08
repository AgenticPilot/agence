# Mattermost

<img src="logos/mattermost.jpg" width="32" alt=""> Site officiel : [mattermost.com](https://mattermost.com)

## Ce que c'est

Messagerie d'équipe, alternative libre à Slack : canaux, messages directs, fils de discussion, recherche, webhooks entrants et sortants compatibles avec ceux de Slack, et une API. Édition Team, la version libre ; certaines fonctions (Playbooks, par exemple) demandent une licence et restent désactivées.

## Accès

| Depuis | Adresse |
|---|---|
| Toute machine du réseau Tailscale | `http://mattermost.agence.internal` |
| Téléphone | appli Mattermost (libre, F-Droid ou Play Store), même adresse, Tailscale actif |

Compte administrateur créé à l'installation : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/mattermost/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Adresse : `COURRIEL` de `agence.conf`. Le compte est membre de l'équipe « agence », créée avec lui. Les inscriptions libres sont fermées par défaut : inviter les autres comptes.

## Les agents

Chaque agent Paperclip de l'organisation Agence a un compte (`cadreur`, `dev-front`, `dev-back`, `gardien`, `controleur-visuel`, `explorateur`, adresse `<id>@agents.local`), membre de l'équipe « agence ». Leur mot de passe est aléatoire et n'est gardé nulle part : ils passent par un jeton d'API personnel, rangé dans `~/.config/agents/<id>/mattermost` (droits 600). Comptes créés le 12/10/2026 avec l'administration locale :

```sh
docker exec mattermost-app-1 mmctl --local user create --email <id>@agents.local --username <id> --nickname "<nom>" --password <aléatoire>
docker exec mattermost-app-1 mmctl --local team users add agence <id>
docker exec mattermost-app-1 mmctl --local token generate <id> "agent de l'agence"
```

## Installé comment

[`services/mattermost/compose.yaml`](../../services/mattermost/compose.yaml), d'après le dépôt officiel `mattermost/docker`, sans son nginx (Tailscale publie le port), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `mattermost/mattermost-team-edition` en version figée et PostgreSQL 18. Mot de passe de la base généré à l'installation dans `~/services/mattermost/secrets.env`. Mémoire limitée à 4 Go, comme dans l'exemple officiel. Deux réglages en plus de l'exemple : le mode local (`mmctl --local`, administration par un socket interne au conteneur, jamais exposé) et les jetons d'API personnels.

Mails (notifications, invitations, réinitialisation du mot de passe) envoyés au [Mailpit](mailpit.md) de l'agence. Inscriptions sans invitation fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`).

## Où sont les données

Sous `~/services/mattermost/` : `postgres` (la base), `data` (fichiers envoyés), `config`, `plugins`, `bleve-indexes`. Ce dossier est dans la sauvegarde des services.

## Mettre à jour

Changer la version de l'image dans `services/mattermost/compose.yaml` ([versions](https://github.com/mattermost/mattermost/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh mattermost`. La base est migrée au démarrage : sauvegarder avant.

## Le retirer

`sudo docker compose -p mattermost -f services/mattermost/compose.yaml down`, puis supprimer `~/services/mattermost` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8065 off`.

## Liés

- [Forgejo](forgejo.md) et [GlitchTip](glitchtip.md) : peuvent y envoyer leurs notifications par webhook
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
