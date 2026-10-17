# audit-auto

## Ce que c'est

Lance les contrôles d'un dépôt ou d'un worktree (chaque cible de la `qa` du Makefile, sinon les scripts du `package.json` et l'outillage PHP), plus l'audit des dépendances, et ne rend que l'essentiel : un verdict par contrôle, les lignes d'erreur des échecs, les critères WCAG relevés par axe. `--complet` ajoute e2e, accessibilité et Lighthouse. Le Gardien lit ce rapport au lieu de relancer les outils. Avec `--ticket N`, la durée de l'exécution est notée au Journal du ticket : elle justifie le forfait « Recette automatisée » du devis.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Journaux : `~/.local/share/controle-visuel/audits/<dépôt>-<horodatage>/`.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Appelé par : les devs avant commit, le Gardien (règle `chaine-dev.md`)
- Tourne avec : bash, jq, make, le gestionnaire du dépôt

[Retour à l'agence](../../README.md)
