# maquettes-sites

Maquettes Penpot des sites de démonstration (sites fictifs et portfolio), décrites en Python et poussées dans un Penpot local par son API. Chaque site a ses pages en desktop (1440) et en mobile (390), dessinées avec les composants de [boilerplates-ui](https://github.com/kewinMarchand/boilerplates-ui) rangés dans une bibliothèque Penpot partagée.

> **Dépôt privé.** Le portfolio cite de vrais clients et contient des captures de leurs sites. Ne pas rendre ce dépôt public sans leur accord.

## Ce qu'il contient

| Chemin | Rôle |
|---|---|
| `sites/<site>.py` | Une maquette par site : `NOM` (fichier Penpot), `CHARTE`, `pages()` qui renvoie les pages et leurs écrans. `MINIATURE` (optionnel) choisit l'écran montré en aperçu dans le tableau de bord. |
| `composants.py` | Blocs communs (en-tête, hero, grilles, facettes, newsletter, pied) qui avancent `e.y`. Couleurs de texte et de trait lues dans la palette de l'écran (`e.couleurs`, claire par défaut). |
| `maquette.py` | Écran (`Ecran`), rendu HTML d'aperçu, envoi dans Penpot, mesure exacte des textes. |
| `bibli.py`, `bibliotheque.py` | Composants de boilerplates-ui dessinés pour Penpot, et création de la bibliothèque partagée « Bibliothèque boilerplates-ui » (tokens, une charte par site, composants, icônes). |
| `chartes.py` | Tokens de boilerplates-ui surchargés par site. |
| `icones.py` | Icônes du sprite de boilerplates-ui, et celles de Lucide hors sprite (signalées). |
| `mesure.cjs` | Nombre de lignes de chaque texte tel que Penpot le rend (son balisage dans Chrome). Résultats gardés dans `mesures.json`. |
| `capture.cjs`, `capture_ui.cjs` | Capture du rendu réel d'un écran Penpot, et de l'interface. |
| `chercher_images.py`, `retenir.py` | Recherche de photos libres (Openverse, StockSnap CC0 par défaut), téléchargement sans métadonnées avec crédit dans `images/<site>/credits.json`. |
| `images/`, `polices/` | Photos retenues ; polices Source Sans Pro copiées du conteneur Penpot (licence OFL). |
| `penpot/` | Export `.penpot` de chaque fichier du projet, images incluses, réécrit par `make sauvegarder`. L'historique git date les exports. |

## Prérequis

- Penpot local sur `http://127.0.0.1:9001` (variable `PENPOT_URL`), avec un jeton d'accès dans `~/.config/penpot/jeton` (une ligne, droits 600). Les fichiers vont dans l'équipe Default, projet « Sites clients ».
- boilerplates-ui cloné dans `~/Applications/boilerplates-ui` (variable `BOILERPLATES_UI`) : tokens générés et sprite d'icônes.
- Python 3 et Pillow (`sudo apt install python3-pil`), Node 20 ou plus, Google Chrome ou Chromium (variable `CHROME`), ou Docker.

## Utilisation

```sh
make install                 # Playwright et icônes Lucide
make apercu SITE=phl         # aperçu HTML + captures dans rendus/phl, sans toucher à Penpot
make penpot SITE=phl         # pousse PHL Express dans Penpot et capture le rendu réel
make build                   # les 8 sites, puis l'export dans penpot/
make bibliotheque            # recrée la bibliothèque (voir les pièges), puis make build
make help                    # toutes les commandes
```

Sites : `rrc`, `circuit_center`, `batagora`, `repamoto`, `phl`, `mid`, `portfolio`, `oraki`, `cosidam`, `radio_tuira`, `quai_des_jantes`, `jantes_gommes`.

Avec Docker, mêmes commandes : `make docker-build`, puis `make docker-run CMD="penpot SITE=phl"`. Le conteneur utilise le réseau de l'hôte (Penpot local), monte le jeton en lecture seule et boilerplates-ui depuis `BOILERPLATES_UI`.

Pousser un site **remplace** son fichier Penpot : une retouche faite à la main dans Penpot est perdue. La maquette se modifie dans `sites/<site>.py`.

## Ajouter une page ou un site

1. Écrire la fonction de la page dans `sites/<site>.py` (elle reçoit un `Ecran` et pose ses éléments à partir de `e.y`), l'ajouter à `pages()`.
2. `make apercu SITE=<site>` pour la mise en page, puis `make penpot SITE=<site>` et relire les captures `rendus/<site>/penpot-*.png` : c'est le rendu réel qui fait foi.
3. `make sauvegarder` et commiter `penpot/`.

Un composant qui manque ne se dessine pas ici : il s'ajoute d'abord à boilerplates-ui (puis Storybook, version publiée), et ensuite à `bibli.py`.

## Pièges connus

- **Hauteur des textes** : Penpot coupe un peu plus tôt que la mesure de Pillow (marge de 1 px, espaces de fin). `mesure.cjs` reproduit son balisage de texte dans Chrome ; un texte pas encore mesuré est estimé, puis `generer.py` le mesure et recalcule la page.
- **Rayons** : Penpot lit `r1` à `r4`, pas `rx`/`ry`.
- **Tokens** : propres à chaque fichier, pas partagés par la bibliothèque. Chaque maquette reçoit les tokens et active le thème `Charte/<site>`.
- **Recréer la bibliothèque casse les liens** des maquettes : relancer `make build` juste après.
- **Rendu réel** : `render.html` avec l'en-tête `Authorization: Token` injecté sur `/api` et `/assets`. L'interface s'ouvre par l'adresse Tailscale de la machine, pas `127.0.0.1` (CORS). L'export PNG de Penpot et le lien de partage sont refusés en local.

## Crédits

Photos des sites fictifs : StockSnap (CC0) par Openverse, crédits dans `images/<site>/credits.json`. Photos de Martinique du portfolio : personnelles, sans métadonnées. Polices : Source Sans Pro (SIL Open Font License).
