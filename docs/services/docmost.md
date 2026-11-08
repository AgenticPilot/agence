# Docmost

<img src="logos/docmost.png" width="32" alt=""> Site officiel : [docmost.com](https://docmost.com)

## Ce que c'est

Wiki et documentation collaborative libre (AGPL-3.0) : espaces, pages imbriquées, édition à plusieurs en direct, commentaires, diagrammes (Draw.io, Excalidraw, Mermaid), recherche, import Markdown et Notion, export Markdown et PDF. C'est le wiki retenu pour l'agence (choix du 30/10/2026, face à BookStack) : la documentation interne, les procédures et les notes de projet, ailleurs que dans les dépôts.

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8115` |
| Autres machines, téléphone (Tailscale) | `http://docmost.agence.internal` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf`, mot de passe `ADMIN_PASSWORD` de `~/services/docmost/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Ce premier compte crée l'espace de travail « Agence » ; les autres comptes n'entrent que sur invitation (pas d'inscription publique). Mails (invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md). Service à la demande : en veille au repos, réveillé par la première connexion.

## Installé comment

[`services/docmost/compose.yaml`](../../services/docmost/compose.yaml), d'après le `docker-compose.yml` officiel de Docmost, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `docmost/docmost`, PostgreSQL 18 et Redis 8, en versions figées. Mots de passe et `APP_SECRET` générés à l'installation dans `~/services/docmost/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/docmost/` : `postgres` (la base : pages, comptes, historique), `storage` (pièces jointes et images), `redis` (file d'attente). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/docmost/compose.yaml` ([versions](https://github.com/docmost/docmost/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh docmost`.

## Le retirer

`sudo docker compose -p docmost -f services/docmost/compose.yaml down`, puis supprimer `~/services/docmost` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8115 off`.

## Liés

- [Mattermost](mattermost.md) : la messagerie, l'autre outil d'échanges
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Tailscale (dépôt installation, `logiciels/reseau-et-synchro/tailscale.md`) : l'accès depuis le téléphone
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
