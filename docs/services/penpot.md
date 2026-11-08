# Penpot

<img src="logos/penpot.png" width="32" alt=""> Site officiel : [penpot.app](https://penpot.app)

## Ce que c'est

Outil de design et de prototypage libre (MPL-2.0), alternative à Figma : maquettes, composants, design systems, prototypes cliquables, inspection et export en CSS et SVG. Fondé sur les standards du web.

## Accès

`http://penpot.agence.internal` par Tailscale (`http://localhost:9001` sur la machine). Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf` (`admin@outils.local` par défaut), mot de passe `ADMIN_PASSWORD` de `~/services/penpot/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Les inscriptions restent ouvertes tant que `INSCRIPTIONS=oui` dans `agence.conf` : passer à `non` et relancer `install.sh penpot` pour les fermer. Mails (invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md).

## Installé comment

[`services/penpot/compose.yaml`](../../services/penpot/compose.yaml), lancé par `install.sh` de ce dépôt, version `2.18` : frontend, backend, exporter, PostgreSQL 15 et Valkey. Allégé par rapport au fichier officiel : sans console d'administration, serveur MCP ni capteur d'e-mails, **télémétrie coupée**, pas d'envoi d'e-mail (vérification d'adresse désactivée). Secrets `PENPOT_SECRET_KEY` (64 caractères hexadécimaux) et `DB_PASSWORD` dans `~/services/penpot/secrets.env`. Service lourd : seulement sur une machine d'au moins 32 Go.

Tout passe en HTTP par Tailscale (déjà chiffré) : les cookies « sécurisés » sont donc désactivés, comme le prévoit Penpot pour ce cas.

## Où sont les données

`~/services/penpot/` : `postgres` (projets) et `assets` (images, polices importées). Inclus dans la sauvegarde restic.

## Le retirer

`sudo docker compose -p penpot -f services/penpot/compose.yaml down`, `tailscale serve --http=9001 off`, puis supprimer `~/services/penpot`.

## Liés

- Dessin vectoriel : Inkscape (dépôt installation, `logiciels/multimedia/README.md`), suite craft
- Même famille : services auto-hébergés de Nextcloud (dépôt installation, `logiciels/auto-heberge/nextcloud.md`)

[Retour à l'agence](../../README.md)
