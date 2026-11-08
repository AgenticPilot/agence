# Kimai

<img src="logos/kimai.png" width="32" alt=""> Site officiel : [kimai.org](https://www.kimai.org)

## Ce que c'est

Suivi du temps libre (AGPL-3.0), construit sur Symfony : temps par client, projet et activité, feuilles de temps, rapports, factures dans l'édition libre, et une API REST. C'est l'alternative libre retenue à Harvest (comparaison du 11/10/2026).

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8010` |
| Autres machines, téléphone (Tailscale) | `http://kimai.agence.internal` |

Compte administrateur créé à l'installation : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/kimai/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Connexion aussi possible avec son adresse, `COURRIEL` de `agence.conf`. Langue des nouveaux clients (et de leurs factures) : français, réglée au premier démarrage. Inscription publique fermée sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`) (réglage posé par `apres.sh`). Mails (réinitialisation du mot de passe) dans [Mailpit](mailpit.md).

## Installé comment

[`services/kimai/compose.yaml`](../../services/kimai/compose.yaml), d'après la documentation officielle Docker Compose de Kimai, lancé par `install.sh` de ce dépôt seulement sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `kimai/kimai2` en version figée (variante Apache) et MySQL 8.3. Mots de passe et `APP_SECRET` générés à l'installation dans `~/services/kimai/secrets.env` (droits 600), jamais dans le dépôt. Les noms d'hôte acceptés sont dans `TRUSTED_HOSTS`. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/kimai/` : `mysql` (la base), `data` (fichiers de l'application, factures), `plugins`. Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/kimai/compose.yaml` ([versions](https://github.com/kimai/kimai/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh kimai`.

## Le retirer

`sudo docker compose -p kimai -f services/kimai/compose.yaml down`, puis supprimer `~/services/kimai` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8010 off`.

## Liés

- [Teable](teable.md) : les tickets et la production, l'autre outil d'agence
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Tailscale (dépôt installation, `logiciels/reseau-et-synchro/tailscale.md`) : l'accès depuis le téléphone
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
