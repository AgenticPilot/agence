# Dolibarr

<img src="logos/dolibarr.png" width="32" alt=""> Site officiel : [dolibarr.org](https://www.dolibarr.org)

## Ce que c'est

ERP et comptabilité libre (GPL-3.0) : tiers, devis, factures, banque, comptabilité avec export FEC, et une API REST. Retenu à l'essai comme outil de comptabilité d'une petite activité française (comparaison du 11/10/2026) : seul candidat avec licence libre claire, image Docker officielle et export FEC vérifié dans son code. À vérifier en l'essayant : plan comptable français, TVA, rapprochement bancaire, API.

## Accès

| Depuis | Adresse |
|---|---|
| La machine qui l'héberge | `http://localhost:8020` |
| Les autres appareils (Tailscale) | `http://dolibarr.agence.internal` |

Compte : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/dolibarr/secrets.env`, créé au premier démarrage. Le changer ensuite et le ranger dans KeePassXC. Les modules (tiers, factures, banque, comptabilité) s'activent dans *Configuration*, *Modules*. Session : 24 h d'inactivité au plus (réglage `MAIN_SESSION_TIMEOUT` à 86400, *Configuration*, *Sécurité*), le plafond fixé par le code de Dolibarr. Le cookie de session tombe à la fermeture du navigateur, sauf si celui-ci restaure la session précédente.

## Installé comment

[`services/dolibarr/compose.yaml`](../../services/dolibarr/compose.yaml), d'après l'exemple officiel du dépôt Dolibarr/dolibarr-docker, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `dolibarr/dolibarr` en version figée et MariaDB 11. Pays de la société : France (`DOLI_COMPANY_COUNTRYCODE`). Mots de passe générés à l'installation dans `~/services/dolibarr/secrets.env` (droits 600), jamais dans le dépôt.

## Où sont les données

Sous `~/services/dolibarr/` : `db` (la base), `documents` (pièces, factures PDF), `custom` (modules ajoutés). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/dolibarr/compose.yaml` ([versions](https://github.com/Dolibarr/dolibarr/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh dolibarr`. La base est migrée au démarrage. Sauvegarder `~/services/dolibarr` avant.

## Le retirer

`sudo docker compose -p dolibarr -f services/dolibarr/compose.yaml down`, puis supprimer `~/services/dolibarr` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8020 off`.

## Liés

- [Kimai](kimai.md) : les temps passés, base des factures
- [Mailpit](mailpit.md) : où arrivent ses mails (réglages SMTP posés par `apres.sh`)
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
