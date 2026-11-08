# Teable

<img src="logos/teable.png" width="32" alt=""> Site officiel : [teable.ai](https://teable.ai)

## Ce que c'est

Base de données en tableaux, libre (cœur sous AGPL-3.0, kits de développement sous MIT) : des tables à champs libres, des vues grille, kanban et formulaire, des commentaires sur chaque fiche, des automatisations et une API. C'est l'alternative libre retenue à Podio pour suivre des tickets et une production d'agence, avec Baserow ou OpenProject en plans B (comparaison du 11/10/2026).

## Accès

| Depuis | Adresse |
|---|---|
| Autres machines, téléphone (Tailscale) | `http://teable.agence.internal` |

Utiliser l'adresse Tailscale même sur la machine hôte : c'est celle déclarée dans `PUBLIC_ORIGIN`, et l'application s'y attend. Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf` (`admin@outils.local` par défaut), mot de passe `ADMIN_PASSWORD` de `~/services/teable/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Ce compte administre l'instance ; les inscriptions sont fermées après sa création sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`), réglage posé par `apres.sh`. Mails (invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md).

## Installé comment

[`services/teable/compose.yaml`](../../services/teable/compose.yaml), d'après l'exemple officiel « standalone » du dépôt Teable, lancé par `install.sh` de ce dépôt seulement sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `ghcr.io/teableio/teable` en version figée, PostgreSQL 15 et Redis 7. Mots de passe générés à l'installation dans `~/services/teable/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/teable/` : `postgres` (la base), `assets` (pièces jointes), `redis` (cache). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Les versions sont publiées sous la forme `release.<date>.<numéro>` ([versions](https://github.com/teableio/teable/releases)). Changer le tag dans `services/teable/compose.yaml`, vérifier avec `bash install.sh --verifier`, puis `bash install.sh teable`.

## Le retirer

`sudo docker compose -p teable -f services/teable/compose.yaml down`, puis supprimer `~/services/teable` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8040 off`.

## Liés

- [Kimai](kimai.md) : le suivi du temps, l'autre outil d'agence
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Tailscale (dépôt installation, `logiciels/reseau-et-synchro/tailscale.md`) : l'accès depuis le téléphone
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
