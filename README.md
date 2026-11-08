# maquettes-sites

Maquettes Penpot des sites de démonstration (sites fictifs et portfolio), décrites en Python et poussées dans un Penpot local par son API. Chaque site a ses pages en desktop (1440), en tablette (768) et en mobile (390) (le portfolio : desktop et mobile), dessinées avec les composants de [boilerplates-ui](https://github.com/kewinMarchand/boilerplates-ui) rangés dans une bibliothèque Penpot partagée.

> **Dépôt privé.** Le portfolio cite de vrais clients et contient des captures de leurs sites. Ne pas rendre ce dépôt public sans leur accord.

## Ce qu'il contient

| Chemin | Rôle |
|---|---|
| `sites/<site>.py` | Une maquette par site : `NOM` (fichier Penpot), `CHARTE`, `pages()` qui renvoie les pages et leurs écrans. `MINIATURE` (optionnel) choisit l'écran montré en aperçu dans le tableau de bord. |
| `composants.py` | Blocs communs (en-tête, hero, grilles, facettes, newsletter, pied) qui avancent `e.y`, aux trois largeurs : en tablette (`tablette(e)`), mise en page mobile des fronts (menu burger, filtres en panneau) avec gouttière de 24, grilles sur deux colonnes (`colonnes(e, …)`), carrousel à deux diapositives. Grille d'articles des fronts (`grille(…, une=…)`) : article à la une sur 8 colonnes et les deux autres empilés sur 4 en desktop, 6/6 en tablette. Couleurs de texte et de trait lues dans la palette de l'écran (`e.couleurs`, claire par défaut). |
| `charte_graphique.py` | Page « Charte graphique » ajoutée à chaque site (aperçu et Penpot) : palette de sa charte avec le contraste du texte prévu sur chaque couleur, typographie, espacements, rayons, et les composants de la bibliothèque que ses pages instancient. |
| `maquette.py` | Écran (`Ecran`), rendu HTML d'aperçu, envoi dans Penpot, mesure exacte des textes. |
| `bibli.py`, `bibliotheque.py` | Composants de boilerplates-ui dessinés pour Penpot, et mise à jour en place de la bibliothèque partagée « Bibliothèque boilerplates-ui » (tokens, une charte par site, composants, icônes). État du dernier passage : `penpot/bibliotheque-etat.json`.
| `synchroniser.py` | Accepte « Mettre à jour » dans chaque maquette dont un composant de la bibliothèque a changé (ouvre le fichier dans l'interface et clique). | |
| `chartes.py` | Tokens de boilerplates-ui surchargés par site. |
| `icones.py` | Icônes du sprite de boilerplates-ui, et celles de Lucide hors sprite (signalées). |
| `mesure.cjs` | Nombre de lignes de chaque texte tel que Penpot le rend (son balisage dans Chrome). Résultats gardés dans `mesures.json`. |
| `capture.cjs`, `capture_ui.cjs` | Capture du rendu réel d'un écran Penpot, et de l'interface. |
| `chercher_images.py`, `retenir.py` | Recherche de photos libres (Openverse, StockSnap CC0 par défaut), téléchargement sans métadonnées avec crédit dans `images/<site>/credits.json`. |
| `images/`, `polices/` | Photos retenues ; polices Source Sans Pro copiées du conteneur Penpot (licence OFL). |
| `penpot/` | Export `.penpot` de la bibliothèque et des maquettes du projet « Sites clients », images incluses, réécrit par `make sauvegarder` (`Portfolio.penpot` : dernier export, le portfolio n'est plus envoyé dans Penpot). L'historique git date les exports. |

## Prérequis

- Penpot local sur `http://127.0.0.1:9001` (variable `PENPOT_URL`), avec un jeton d'accès dans `~/.config/penpot/jeton` (une ligne, droits 600). Tout va dans l'équipe « agence » : la bibliothèque dans le projet « Bibliothèques », les maquettes des sites ensemble dans le projet « Sites clients » (une grille dans le tableau de bord). Les projets au nom des clients ne contiennent que les maquettes de tickets des agents. Le portfolio cite de vrais clients : il n'est jamais envoyé dans ce Penpot (`PENPOT = False`), seulement en aperçu HTML, en attendant un Penpot perso.
- boilerplates-ui cloné dans `~/Applications/boilerplates-ui` (variable `BOILERPLATES_UI`) : tokens générés et sprite d'icônes.
- Python 3 et Pillow (`sudo apt install python3-pil`), Node 20 ou plus, Google Chrome ou Chromium (variable `CHROME`), ou Docker.

## Utilisation

```sh
make install                 # Playwright et icônes Lucide
make apercu SITE=phl         # aperçu HTML + captures dans rendus/phl, sans toucher à Penpot
make penpot SITE=phl         # pousse PHL fast dans Penpot et capture le rendu réel
make build                   # les sites de l'agence (pas le portfolio), puis l'export dans penpot/
make bibliotheque            # met à jour la bibliothèque en place (FORCER=1 écrase les retouches faites à la main)
make synchroniser            # accepte « Mettre à jour » dans les maquettes concernées
make help                    # toutes les commandes
```

Sites : `rrc`, `circuit_center`, `batagora`, `repamoto`, `phl`, `mid`, `portfolio`, `oraki`, `cosidam`, `radio_tuira`, `quai_des_jantes`, `jantes_gommes`, `wering`.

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
- **Bibliothèque mise à jour en place** : même fichier, mêmes identifiants (uuid5), les maquettes gardent leurs liens. Seuls les composants changés dans le code sont réécrits ; un composant retouché à la main dans Penpot depuis le dernier passage n'est pas écrasé (conflit signalé).
- **Modifier, jamais retirer puis reposer** une forme du composant principal : Penpot y verrait une forme supprimée et une nouvelle, et la synchronisation remplacerait la copie en perdant ses surcharges. Les tracés s'envoient alors en binaire (`penpot/path-data`, 28 octets par segment), le seul format accepté en transit.
- **Date des composants** : Penpot ne propose « Mettre à jour » que pour un composant dont la date a avancé, et seule une vraie modification (`mod-obj` qui change une valeur) la fait avancer. Il n'affiche le bandeau que si la synchronisation changerait quelque chose ; sinon `synchroniser.py` note la synchronisation.
- **Surcharges des copies** (Penpot 2.18) : `content-group` précisé par `text-content-text` (texte) ou `text-content-attribute` (style), `name-group` pour un nom propre. Une copie aux couleurs d'une charte ou d'une autre taille est surchargée (`fill-group`, `geometry-group`) : un changement de couleur ou de position du composant ne l'atteint pas, `make build` la refait.
- **Une seule bibliothèque par équipe** : la bibliothèque se partage dans l'équipe « agence » seulement.
- **Rendu réel** : `render.html` avec l'en-tête `Authorization: Token` injecté sur `/api` et `/assets`. L'interface s'ouvre par l'adresse Tailscale de la machine, pas `127.0.0.1` (CORS). L'export PNG de Penpot et le lien de partage sont refusés en local.

## Crédits

Photos des sites fictifs : StockSnap (CC0) par Openverse, crédits dans `images/<site>/credits.json`. Photos de Martinique du portfolio : personnelles, sans métadonnées. Polices : Source Sans Pro (SIL Open Font License).
