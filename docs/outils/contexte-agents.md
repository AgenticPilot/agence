# contexte-agents

## Ce que c'est

Octets injectés à chaque run de chaque agent : consignes (`AGENTS.md` sans front matter) et descriptions des skills qui lui sont données (`skillsAgence`). `--verifier` rend 1 si un agent dépasse son plafond (13 000 par défaut, `plafondContexte` dans son front matter). Sert à tenir le coût en jetons.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`.

## Où sont les fichiers

Aucun fichier.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Lit : `services/paperclip/agents/`, `services/paperclip/skills/`
- Tourne avec : bash, awk

[Retour à l'agence](../../README.md)
