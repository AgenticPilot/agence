# capture-ecarts

## Ce que c'est

Captures d'une page à plusieurs largeurs et comparaison pixel à pixel avec des références (maquette ou capture précédente), faite dans le navigateur, sans dépendance ajoutée. Ne signale que les largeurs au-delà du seuil, avec une image des écarts en rouge. Avec `--ticket N`, la durée de l'exécution est notée au Journal du ticket : elle justifie le forfait « Recette automatisée » du devis.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Captures et écarts dans le dossier donné par `--sortie` (d'ordinaire `~/.local/share/controle-visuel/<dépôt>/<ticket>/`).

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Appelé par : le Contrôleur Visuel, le Graphiste
- Tourne avec : Node, le Playwright d'un dépôt de `~/Applications`, navigateurs de `~/.cache/ms-playwright` (bibliothèques système : `services/paperclip/Dockerfile`)

[Retour à l'agence](../../README.md)
