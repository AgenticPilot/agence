# jetons

## Ce que c'est

Crée les comptes des agents et tous les jetons d'API des outils d'agence, sans rien afficher, pour qu'aucun jeton ne soit à fabriquer à la main. Mes jetons, ceux du compte administrateur de chaque outil : `~/.config/<outil>/jeton` (Kimai, Teable, Penpot, Forgejo, Dolibarr, Mattermost, GlitchTip). Les agents (`AGENTS_OUTILS` de `agence.conf`, les 6 agents de l'organisation par défaut) : comptes Kimai, Forgejo (interface en français) et Mattermost (équipe « agence »), jetons dans `~/.config/agents/<agent>/{kimai,forgejo,mattermost}`, droits 600. Relançable : un jeton qui répond encore à l'API est gardé, un compte qui existe n'est pas recréé.

Chaque outil a sa voie : Kimai garde ses jetons en clair dans sa base (insérés en SQL), Forgejo et Mattermost ont une commande d'administration, Teable et Penpot passent par une session ouverte avec `ADMIN_PASSWORD`, Dolibarr prend la clé posée sur le compte `admin` (module API activé à l'installation), GlitchTip un jeton créé par sa console Django avec toutes les portées. Le jeton Teable porte toutes les actions de Teable : un jeton n'a que les droits listés, même en « accès complet ».

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Lancé par `install.sh` après les services (il lit `~/services/<outil>/secrets.env` et passe par `sudo docker exec`), puis coffre-outils (dépôt installation, `logiciels/scripts-maison/coffre-outils.md`) pour ranger les jetons dans KeePassXC.

## Le retirer

Supprimer la commande. Les comptes et les jetons restent dans les outils.

## Liés

- Lu par : [temps](temps.md), [ticket](ticket.md), [maquette](maquette.md), [facture](facture.md), [donnees-fictives](donnees-fictives.md)
- Rangés par : coffre-outils (dépôt installation, `logiciels/scripts-maison/coffre-outils.md`)

[Retour à l'agence](../../README.md)
