# jetons

## Ce que c'est

Crée les comptes des agents et tous les jetons d'API des outils d'agence, sans rien afficher, pour qu'aucun jeton ne soit à fabriquer à la main. Mes jetons, ceux du compte administrateur de chaque outil : `~/.config/<outil>/jeton` (Kimai, Teable, Penpot, Forgejo, Dolibarr, Mattermost, GlitchTip). Les agents (`AGENTS_OUTILS` de `agence.conf`, les 7 agents de l'organisation par défaut) : comptes Kimai, Forgejo (interface en français), Mattermost (équipe « agence ») et Penpot (équipe « agence » : éditeur pour le graphiste, lecteur pour les autres, qui voient, inspectent et commentent sans modifier), jetons dans `~/.config/agents/<agent>/{kimai,forgejo,mattermost,penpot}`, droits 600. Relançable : un jeton qui répond encore à l'API est gardé, un compte qui existe n'est pas recréé.

Chaque outil a sa voie : Kimai garde ses jetons en clair dans sa base (insérés en SQL), Forgejo et Mattermost ont une commande d'administration, Teable et Penpot passent par une session ouverte avec `ADMIN_PASSWORD` (pour les agents Penpot : compte créé par sa commande d'administration, mot de passe aléatoire jamais gardé, rôle posé dans sa base), Dolibarr prend la clé posée sur le compte `admin` (module API activé à l'installation), GlitchTip un jeton créé par sa console Django avec toutes les portées. Le jeton Teable porte toutes les actions de Teable : un jeton n'a que les droits listés, même en « accès complet ». Teable : chaque agent a un compte (`<agent>@agents.local`, mot de passe dans `~/.config/agents/<agent>/teable-mdp`), collaborateur « editor » de l'espace Agence, et un jeton limité aux tickets (lire, modifier, commenter) ; l'instance refuse les inscriptions, `jetons` les ouvre le temps de créer un compte manquant et les referme aussitôt. `jetons teable` (ou plusieurs noms d'outils) ne traite que ces outils.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Lancé par `install.sh` après les services (il lit `~/services/<outil>/secrets.env` et passe par `sudo docker exec`), puis coffre-outils (dépôt installation, `logiciels/scripts-maison/coffre-outils.md`) pour ranger les jetons dans KeePassXC.

## Le retirer

Supprimer la commande. Les comptes et les jetons restent dans les outils.

## Liés

- Lu par : [temps](temps.md), [ticket](ticket.md), [maquette](maquette.md), [facture](facture.md), [donnees-fictives](donnees-fictives.md)
- Rangés par : coffre-outils (dépôt installation, `logiciels/scripts-maison/coffre-outils.md`)

[Retour à l'agence](../../README.md)
