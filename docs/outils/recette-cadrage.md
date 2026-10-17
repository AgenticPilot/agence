# recette-cadrage

## Ce que c'est

Crée dans Teable des tickets clients fictifs écrits bruts, chacun avec un piège de cadrage (besoin caché, demande floue, performance sans chiffre, sécurité et RGPD…), pour recetter la chaîne. Jeu « recette » par défaut, jeu « agence » pour le chantier interne. Un titre déjà présent n'est pas recréé ; `--liste` montre les pièges.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`.

## Où sont les fichiers

Demandes : `donnees/demandes-recette.json`, `donnees/demandes-agence.json`.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Écrit dans : Teable (par `ticket creer`)
- Tourne avec : bash, jq

[Retour à l'agence](../../README.md)
