# recette-cadrage

## Ce que c'est

Crée dans Teable les tickets d'un jeu de demandes écrites brutes, pour éprouver la chaîne de cadrage et les estimations. Jeu « agence » par défaut : le chantier interne, identité et site de l'agence (`donnees/demandes-agence.json`) ; `--jeu J` lit `donnees/demandes-J.json`. Un titre déjà présent n'est pas recréé ; `--liste` montre les pièges.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`.

## Où sont les fichiers

Demandes : `donnees/demandes-agence.json`.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Écrit dans : Teable (par `ticket creer`)
- Tourne avec : bash, jq

[Retour à l'agence](../../README.md)
