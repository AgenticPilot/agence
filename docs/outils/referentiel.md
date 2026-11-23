# referentiel

## Ce que c'est

Une section d'un texte officiel du dossier des référentiels du coffre (RGAA, WCAG, WAI-ARIA, OWASP ASVS, RGESN, Opquast, Core Web Vitals, guide RGPD de la CNIL, PHP-FIG, bonnes pratiques Symfony), au lieu d'un fichier entier : les agents tranchent avec le texte et citent son numéro. `referentiel liste` dit quelle référence pour quelle question ; un numéro inconnu rend le code 1, il ne se cite pas.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

`~/Documents/03-ressources/docs/dev/referentiels/` (monté en lecture seule dans le conteneur Paperclip), autre racine par `REFERENTIELS`.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Lit : le dossier des référentiels du coffre ; règle des agents : `services/paperclip/regles/referentiels.md`
- Tourne avec : bash, awk

[Retour à l'agence](../../README.md)
