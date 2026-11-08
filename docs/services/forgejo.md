# Forgejo

<img src="logos/forgejo.png" width="32" alt=""> Site officiel : [forgejo.org](https://forgejo.org)

## Ce que c'est

Forge git libre et légère (dépôts, tickets, pull requests, intégration continue compatible GitHub Actions), maintenue par l'association Codeberg. Ici, elle sert de **miroir privé** des dépôts GitHub : une copie de tout l'historique, chez soi, resynchronisée toutes les 8 heures.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:3030` |
| Autres machines, téléphone (Tailscale) | `http://forgejo.agence.internal` |

Compte : `agence` (Forgejo réserve le nom `admin`), mot de passe `ADMIN_PASSWORD` de `~/services/forgejo/secrets.env`. Inscriptions fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`), consultation réservée aux comptes connectés. Mails (réinitialisation du mot de passe, administration) dans [Mailpit](mailpit.md) ; pas de notifications de dépôt par mail, trop nombreuses avec les agents.

## Les miroirs

Les dépôts de `MIROIRS_GITHUB` (`agence.conf`, aucun par défaut), du compte `GITHUB_COMPTE`. Un dépôt privé demande un jeton GitHub en lecture seule :

1. github.com, *Settings*, *Developer settings*, *Personal access tokens*, *Fine-grained tokens* : accès aux seuls dépôts à copier, permission **Contents : Read-only**.
2. `echo 'GITHUB_MIROIR_TOKEN=<jeton>' >> ~/services/forgejo/secrets.env`
3. `bash install.sh forgejo` : crée les miroirs manquants, sans toucher aux autres.

Les dépôts modèles (« template ») publics du compte GitHub sont copiés de même, sans jeton, et marqués modèles : *Nouveau dépôt*, *Modèle*, pour partir d'un boilerplate. Un miroir raté (dépôt privé sans jeton) est supprimé aussitôt, pour être retenté au passage suivant.

Un jeton expiré bloque la resynchronisation : Forgejo l'affiche sur la page de chaque miroir. Le remplacer dans `secrets.env` et dans *Paramètres* du dépôt, *Miroir*.

## Installé comment

[`services/forgejo/compose.yaml`](../../services/forgejo/compose.yaml), lancé par `install.sh` de ce dépôt, puis [`miroirs.sh`](../../services/forgejo/miroirs.sh) pour le compte et les miroirs : image `codeberg.org/forgejo/forgejo:16`, base SQLite, sans SSH (les miroirs passent par HTTPS). Port sur la machine seulement, publié par `tailscale serve --http=3030`.

## Où sont les données

`~/services/forgejo/` : dépôts, base, configuration (`gitea/conf/app.ini`) et `secrets.env`. Inclus dans la sauvegarde restic.

## Le retirer

`sudo docker compose -p forgejo -f services/forgejo/compose.yaml down`, `tailscale serve --http=3030 off`, puis supprimer `~/services/forgejo` et le jeton sur GitHub.

## Liés

- Copie de : Git (dépôt installation, `logiciels/developpement/git.md`), GitHub CLI (dépôt installation, `logiciels/developpement/gh.md`)
- Sauvegardé par : sauvegarde-stockage (dépôt installation, `logiciels/scripts-maison/sauvegarde-stockage.md`)

[Retour à l'agence](../../README.md)
