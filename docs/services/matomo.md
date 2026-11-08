# Matomo

<img src="logos/matomo.png" width="32" alt=""> Site officiel : [matomo.org](https://matomo.org)

## Ce que c'est

Mesure d'audience libre (GPL-3.0), alternative à Google Analytics : visites, pages, sources, objectifs, sans données envoyées à un tiers. Ici, un site par client, pour suivre l'audience de son appli une fois déployée.

## Accès

| Depuis | Adresse |
|---|---|
| Toute machine du réseau Tailscale | `http://matomo.agence.internal` |

Compte administrateur créé à l'installation : `admin`, mot de passe `ADMIN_PASSWORD` de `~/services/matomo/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Pas d'inscription publique. Mails (rapports programmés, réinitialisation du mot de passe) dans [Mailpit](mailpit.md), réglages SMTP posés par `apres.sh`. Jeton d'API du compte : `~/.config/matomo/jeton`, créé par [jetons](../outils/jetons.md). Sites : « Agence (FICTIF) », puis un par client (RRC, Repamoto, Batagora, PHL fast, TID e-shop, Circuit Center, Oraki, Cosidam, Radio Tuira, Quai des Jantes, Jantes & Gommes, Wering), créés par [donnees-fictives](../outils/donnees-fictives.md) avec une adresse fictive à remplacer au déploiement. Le code de suivi d'un site est dans *Administration*, *Sites*, *Code de suivi*.

## Installé comment

[`services/matomo/compose.yaml`](../../services/matomo/compose.yaml) : image officielle `matomo` (variante apache) en version figée et MariaDB 11, lancé par `install.sh` de ce dépôt. Matomo n'a pas de commande d'installation : [`compte.sh`](../../services/matomo/compte.sh) pilote son assistant web étape par étape (base, tables, compte, premier site, réglages), puis ajoute l'adresse de la machine aux hôtes de confiance (`trusted_hosts`). Adresses IP des visiteurs anonymisées, « Ne pas me suivre » respecté.

## Où sont les données

Sous `~/services/matomo/` : `db` (la base), `html` (application et `config/config.ini.php`). Ce dossier est dans la sauvegarde des services.

## Mettre à jour

Changer la version de l'image dans `services/matomo/compose.yaml` ([versions](https://hub.docker.com/_/matomo)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh matomo`. La base est migrée au premier passage dans l'interface : sauvegarder avant.

## Le retirer

`sudo docker compose -p matomo -f services/matomo/compose.yaml down`, puis supprimer `~/services/matomo`, le retirer de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) et `tailscale serve --http=8030 off`.

[Retour à l'agence](../../README.md)
