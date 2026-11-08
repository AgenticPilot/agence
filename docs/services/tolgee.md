# Tolgee

<img src="logos/tolgee.png" width="32" alt=""> Site officiel : [tolgee.io](https://tolgee.io)

## Ce que c'est

Plateforme de traduction libre (Apache-2.0) pour les sites et applications : clés de traduction par projet, langues, mémoire de traduction, traduction en contexte (on clique sur un texte de la page, on le traduit sur place avec le SDK Tolgee), import et export des fichiers i18n (JSON, YAML, PO, XLIFF…) et une API REST. C'est l'alternative libre retenue à Lokalise et Crowdin pour les sites multilingues des clients.

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8100` |
| Autres machines, téléphone (Tailscale) | `http://tolgee.agence.internal` |

Compte administrateur créé au premier démarrage : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/tolgee/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Inscriptions fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`) : les autres comptes entrent sur invitation à un projet, reçue dans [Mailpit](mailpit.md). Service à la demande : en veille au repos, réveillé par la première connexion.

## Installé comment

[`services/tolgee/compose.yaml`](../../services/tolgee/compose.yaml), d'après la documentation officielle (variante avec PostgreSQL séparé, la base intégrée à l'image disparaissant avec Tolgee 4), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `tolgee/tolgee` et PostgreSQL 17, en versions figées, réglages par variables d'environnement. Mots de passe et secret des jetons générés à l'installation dans `~/services/tolgee/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/tolgee/` : `postgres` (la base : projets, clés, traductions, comptes), `data` (fichiers envoyés, captures d'écran des clés). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/tolgee/compose.yaml` ([versions](https://github.com/tolgee/tolgee-platform/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh tolgee`.

## Le retirer

`sudo docker compose -p tolgee -f services/tolgee/compose.yaml down`, puis supprimer `~/services/tolgee` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8100 off`.

## Liés

- [Forgejo](forgejo.md) : les dépôts des sites, où vivent les fichiers de traduction exportés
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Tailscale (dépôt installation, `logiciels/reseau-et-synchro/tailscale.md`) : l'accès depuis le téléphone
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
