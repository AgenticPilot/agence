# carte-depot

## Ce que c'est

Carte compacte d'un dépôt, 4 ko au plus : pile et versions installées, commandes du Makefile, documentation et ADR, modules, routes, points de rupture, ressources API Platform, hooks et composants exportés. Régénérée seulement quand le commit change. Les agents la lisent avant d'explorer, au lieu de refaire la même exploration à chaque tâche.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

`~/.config/memoire/pro/reference/depot-<dépôt>/carte.md` (mémoire de l'agence, ignorée par git), à côté de la fiche du dépôt `fiche.md`, tenue par les agents.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Appelé par : l'aiguillage, les agents (règle `memoire-longue.md`)
- Tourne avec : bash, git, jq, ripgrep

[Retour à l'agence](../../README.md)
