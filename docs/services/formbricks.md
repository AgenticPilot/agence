# Formbricks

<img src="logos/formbricks.png" width="32" alt=""> Site officiel : [formbricks.com](https://formbricks.com)

## Ce que c'est

Formulaires et enquêtes libres (AGPL-3.0) : questionnaires par lien, ou intégrés à un site (fenêtre qui s'ouvre sur une page, selon une action du visiteur), logique conditionnelle, plusieurs langues, statistiques et export des réponses. C'est l'alternative libre retenue à Typeform et SurveyMonkey : satisfaction des clients en fin de projet, retours de recette, enquêtes sur les sites des clients.

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8110` |
| Autres machines, téléphone (Tailscale) | `http://formbricks.agence.internal` |

**Premier compte** : créé à la première visite, par la page d'installation de Formbricks (adresse `COURRIEL` de `agence.conf` conseillée, mot de passe à ranger dans KeePassXC) ; pas de `compte.sh` : la version 6.0.2 n'a ni variable de compte initial ni API d'inscription, seulement une action serveur de la page. Ensuite, les autres comptes n'entrent que sur invitation : Formbricks ferme les inscriptions sur une installation auto-hébergée. Les mails (invitations, notifications) arrivent dans [Mailpit](mailpit.md). Service à la demande : en veille au repos, réveillé par la première connexion ; le réveil est plus long que pour les autres outils (une à deux minutes), car les migrations se rejouent à chaque démarrage. Comme pour Documenso, se connecter par l'adresse Tailscale : les cookies sont liés à `WEBAPP_URL`.

## Installé comment

[`services/formbricks/compose.yaml`](../../services/formbricks/compose.yaml), d'après le compose officiel de la version 6.0.2, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`). Neuf conteneurs, dont quatre lancés une fois à chaque démarrage pour les migrations : l'application, PostgreSQL (pgvector), Valkey, SpiceDB (droits d'accès), Hub (stockage des réponses) et Cube (statistiques), en versions figées. Deux fichiers du dépôt officiel sont recopiés dans [`services/formbricks/officiel/`](../../services/formbricks/officiel/LISEZMOI.md) : à recopier de la même version à chaque mise à jour. Le conteneur de l'application rejoint le réseau Docker de Mailpit : **Mailpit doit être démarré avant**. Sous-réseau Docker fixe `10.207.0.0/24`. Rien ne sort : télémétrie (`TELEMETRY_DISABLED`) et vérification des mots de passe en ligne (`PASSWORD_HIBP_CHECK_DISABLED`) coupées. Sans stockage S3 : pas de question à fichier joint. Secrets générés à l'installation dans `~/services/formbricks/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/formbricks/` : `postgres` (les bases : formulaires, réponses, comptes, droits SpiceDB) et `redis` (cache). Ce dossier est dans la sauvegarde restic. Sans `ENCRYPTION_KEY` de `secrets.env`, une partie des données est illisible : les sauvegarder ensemble.

## Mettre à jour

Changer ensemble les versions de `formbricks`, `hub` (celle du `docker-compose.dev.yml` de la version visée) et, si le compose officiel les change, `spicedb` et `cube`, dans `services/formbricks/compose.yaml` ([versions](https://github.com/formbricks/formbricks/releases)) ; recopier `officiel/` depuis la même étiquette ; vérifier avec `bash install.sh --verifier`, puis `bash install.sh formbricks`.

## Le retirer

`sudo docker compose -p formbricks -f services/formbricks/compose.yaml down`, puis supprimer `~/services/formbricks` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8110 off`.

## Liés

- [Mailpit](mailpit.md) : où arrivent ses mails
- [Documenso](documenso.md) : un autre outil branché sur Mailpit
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste

[Retour à l'agence](../../README.md)
