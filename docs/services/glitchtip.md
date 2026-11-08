# GlitchTip

<img src="logos/glitchtip.jpg" width="32" alt=""> Site officiel : [glitchtip.com](https://glitchtip.com)

## Ce que c'est

Suivi des erreurs des applications, libre (MIT) et **compatible avec les SDK Sentry** : une application déjà branchée sur Sentry n'a qu'à changer son adresse de destination (DSN). Erreurs regroupées, traces, alertes, suivi des performances et surveillance de disponibilité des sites. Bien plus léger que Sentry auto-hébergé.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:8000` |
| Autres machines, téléphone (Tailscale) | `http://glitchtip.agence.internal` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf` (`admin@outils.local` par défaut), mot de passe `ADMIN_PASSWORD` de `~/services/glitchtip/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Les inscriptions sont fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`). Mails (alertes, invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md).

Organisation « Agence », équipe « agents » et un projet par client (RRC, Repamoto, Batagora, PHL fast, TID e-shop, Circuit Center, Oraki, Cosidam, Radio Tuira, Quai des Jantes, Jantes & Gommes, Wering), créés par `donnees-fictives` : la clé DSN de chaque projet (*Paramètres* du projet, *Clés client*) branche l'appli du client. Jeton d'API du compte administrateur : `~/.config/glitchtip/jeton`, créé par `jetons`.

## Brancher une application

1. Dans GlitchTip : créer une organisation, puis un projet (PHP, Symfony, JavaScript, Python…), copier son **DSN**.
2. Dans l'application : le SDK Sentry habituel, avec ce DSN. Symfony : `SENTRY_DSN=<dsn>` pour `sentry/sentry-symfony` ; JavaScript : `Sentry.init({ dsn: "<dsn>" })`.

L'application doit pouvoir joindre le serveur : sur le réseau Tailscale, ou en local pendant le développement.

## Installé comment

[`services/glitchtip/compose.yaml`](../../services/glitchtip/compose.yaml), lancé par `install.sh` de ce dépôt : image `glitchtip/glitchtip:6` en mode tout-en-un et PostgreSQL 18, sans Valkey (PostgreSQL sert aussi de file et de cache, pour rester léger). Secrets `SECRET_KEY` et `DB_PASSWORD` générés dans `~/services/glitchtip/secrets.env`. Pas d'envoi d'e-mail configuré : les alertes passent par l'interface, ou par un webhook (ntfy, par exemple).

## Où sont les données

`~/services/glitchtip/` : `postgres` (base) et `uploads`. Inclus dans la sauvegarde restic.

## Le retirer

`sudo docker compose -p glitchtip -f services/glitchtip/compose.yaml down`, `tailscale serve --http=8000 off`, puis supprimer `~/services/glitchtip`.

## Liés

- Alertes possibles vers : ntfy (dépôt installation, `logiciels/auto-heberge/ntfy.md`)
- Même famille : [Forgejo](forgejo.md), services auto-hébergés de développement

[Retour à l'agence](../../README.md)
