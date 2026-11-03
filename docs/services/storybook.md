# Storybook

Site officiel : [storybook.js.org](https://storybook.js.org)

## Ce que c'est

Atelier de composants d'interface, libre (MIT) : chaque composant y est montré dans tous ses états, avec ses contrôles en direct et ses tests d'accessibilité. Ici, c'est le Storybook de boilerplates-ui, la bibliothèque commune des sites de l'agence : les agents et les maquettes s'y réfèrent pour les composants, les variantes et les tokens.

## Accès

| Depuis | Adresse |
|---|---|
| La machine qui l'héberge | `http://localhost:6016` |
| Les autres appareils (Tailscale) | `http://storybook.agence.internal` |

Site statique, sans compte.

## Installé comment

[`services/storybook/compose.yaml`](../../services/storybook/compose.yaml), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`). `preparer.sh` clone boilerplates-ui (dépôt public de `GITHUB_COMPTE`) à l'étiquette `VERSION` de `service.conf`, construit le Storybook dans un conteneur Node jetable, puis nginx (version figée) le sert. Pour une nouvelle version de la bibliothèque : changer `VERSION`, puis `bash install.sh storybook`.

## Où sont les données

`~/services/storybook/site`, le site construit, régénérable à tout moment : il n'a pas besoin de sauvegarde.

[Retour à l'agence](../../README.md)
