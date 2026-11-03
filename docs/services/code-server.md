# code-server

<img src="logos/code-server.png" width="32" alt=""> Site officiel : [coder.com/docs/code-server](https://coder.com/docs/code-server)

## Ce que c'est

VS Code dans le navigateur (licence MIT), servi par la machine hôte : relire ou corriger un worktree depuis le téléphone ou une autre machine du réseau Tailscale. Les extensions viennent d'Open VSX, pas de la boutique de Microsoft. Les diffs des pull requests restent dans [Forgejo](forgejo.md).

## Accès

| Depuis | Adresse |
|---|---|
| Toute machine du réseau Tailscale | `http://code-server.agence.internal` |

Pas d'identifiant, un mot de passe seul : `ADMIN_PASSWORD` de `~/services/code-server/secrets.env`, généré à l'installation et rangé par `coffre-outils` dans « Comptes outils ». En HTTP, le navigateur refuse certaines fonctions réservées aux pages sûres (presse-papiers dans le terminal, aperçu des webviews) : sans gêne pour lire et modifier des fichiers.

## Ce qu'il voit

Deux dossiers seulement, en écriture : `~/Travail/worktrees` (vu comme `/home/coder/worktrees`) et `~/Applications` (`/home/coder/Applications`). Rien d'autre du disque, ni `~/Documents` ni les clés SSH. Le conteneur tourne avec l'utilisateur de la machine : les fichiers modifiés gardent leur propriétaire. Pas de clé SSH ni d'identité git dans le conteneur : commiter et pousser se font depuis la machine.

## Installé comment

[`services/code-server/compose.yaml`](../../services/code-server/compose.yaml), d'après l'image officielle `codercom/code-server` en version figée, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`). Télémétrie désactivée.

## Langue et assistant de code

Interface en français (`--locale fr` et pack de langue officiel `MS-CEINTL.vscode-language-pack-fr`, version figée : les textes plus récents que le pack restent en anglais). Assistant de code : extension Continue, branchée sur les modèles Ollama de la machine ([`continue.yaml`](../../services/code-server/continue.yaml), copié une fois dans `~/services/code-server/continue/config.yaml`). Les deux extensions sont installées par `apres.sh`. Réseau de la machine (écoute en `127.0.0.1:8070`) pour joindre Ollama.

## Où sont les données

Sous `~/services/code-server/` : `config` (réglages) et `local` (extensions, état de l'éditeur). Ce dossier est dans la sauvegarde des services. Le code reste dans les dossiers montés.

## Mettre à jour

Changer la version de l'image dans `services/code-server/compose.yaml` ([versions](https://github.com/coder/code-server/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh code-server`.

## Le retirer

`sudo docker compose -p code-server -f services/code-server/compose.yaml down`, puis supprimer `~/services/code-server`, la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8070 off`.

## Liés

- [Forgejo](forgejo.md) : les dépôts et les diffs des pull requests
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Docker (dépôt installation, `logiciels/developpement/docker.md`)

[Retour à l'agence](../../README.md)
