# Référentiels — trancher avec le texte officiel (agents de l'agence)

Une règle d'accessibilité, de sécurité, de données personnelles, de qualité, d'écoconception, de performance ou de style PHP se tranche avec le texte officiel, jamais de mémoire. Les textes sont dans `{{MAISON}}/Documents/03-ressources/docs/referentiels/` (lecture seule).

- **Une section à la fois** : `referentiel <code> <numéro>` (`{{MAISON}}/.local/bin/referentiel`), jamais le fichier entier. `referentiel liste` dit quelle référence pour quelle question ; `referentiel <code> --titre "texte"` cherche dans les titres.
- **Chaque constat cite son numéro** : `RGAA 3.2`, `WCAG 1.4.3`, `ASVS 6.2.1`, `RGESN 6.1`, `Opquast 69`, `PER-CS 4.2`. Code de retour 1 : le numéro n'existe pas, ne le citez pas.
- **Langage ou framework** : spécification, puis MDN, puis documentation officielle à la version du fichier de verrouillage du projet (`documentations.md` du dossier). Un blog ne tranche rien.
- **Architecture** : `{{MAISON}}/Applications/boilerplates-commun/ARCHITECTURE-DDD.md` ; dans un dépôt, ses ADR acceptées passent avant.

| Rôle | Références à consulter d'abord |
|---|---|
| Cadreur | `rgaa`, `opquast`, `rgpd`, `asvs`, `cwv`, `rgesn` pour les critères d'acceptation |
| Dev Front | `wcag`, `rgaa`, `aria`, `cwv` |
| Dev Back | `psr`, `symfony`, `asvs`, `rgpd`, architecture |
| Gardien | `rgaa`, `wcag`, `aria`, `asvs`, `rgpd`, `rgesn` |
| Contrôleur visuel | `rgaa` 3 (couleurs) et 10 (présentation), `wcag` 1.4 |
| Directeur artistique, Graphiste | `wcag` 1.4.3, 1.4.11, 2.5.5 ; `rgaa` 3, 9 et 10 |
| Explorateur | `opquast`, `rgesn`, `cwv` |
