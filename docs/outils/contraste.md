# contraste

## Ce que c'est

Vérifie les paires de couleurs d'une fiche d'identité contre WCAG 2.1 : texte 4,5:1 (1.4.3), grand texte 3:1, composant d'interface 3:1 (1.4.11). Code de retour 1 si une paire échoue. Avec deux couleurs, une paire seule.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Fiches : `~/.config/memoire/pro/reference/identites/<client>.json` (modèle `_modele.json`), écrites par le Directeur Artistique.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Appelé par : le Directeur Artistique, le Graphiste (skill `maquette`)
- Tourne avec : Python 3

[Retour à l'agence](../../README.md)
