# client

## Ce que c'est

Crée un client de l'agence dans tous ses outils, d'un coup : `client nouveau "<Nom>" --modele next|nuxt|sveltekit|symfony|vanilla|astro [--slug s] [--url u]`.

| Outil | Ce qui est créé |
|---|---|
| Kimai | le client (en français, facturable) et son projet, au nom du client |
| Dolibarr | le tiers (client, France). Pas de devis ni de facture |
| Forgejo | l'organisation `<slug>` (privée), son équipe `agents` avec les agents, et le dépôt `<slug>` forké du modèle front |
| Penpot | rien : le projet du client est créé par [maquette](maquette.md) à sa première maquette de ticket ; la maquette du site est dans le projet « Sites clients » |
| Teable | la valeur « Client » des tickets, sans toucher aux tickets existants |
| GlitchTip | un projet d'erreurs, dans l'organisation Agence |
| Matomo | un site, à l'adresse `--url` (sinon `https://<slug>.invalid`, à corriger au déploiement) |
| Paperclip | le projet du client dans l'organisation Agence, avec le dépôt comme espace de travail |

Le `slug` est tiré du nom (minuscules, sans accents, tirets) ; `--slug` le fixe. Relançable : ce qui existe déjà sous le même nom est gardé, donc une commande interrompue se relance telle quelle. Elle affiche une ligne par outil, avec son lien.

Humain la lance sur la machine : elle utilise les jetons d'administration des outils (`~/.config/<outil>/jeton`), que les agents n'ont pas. Le Cadreur prépare la ligne exacte (skill `nouveau-client`).

### Marque-pages du client

`client nouveau` écrit aussi [`marque-pages/<Nom>.tsv`](../../marque-pages/) : les liens du client dans ses outils (dépôt, maquette, tickets, temps, facturation, erreurs, statistiques, projet Paperclip), une ligne par lien, libellé, tabulation, adresse. Le navigateur « Agence » (`scripts/navigateur.sh` du dépôt installation) en fait un dossier « Clients », un sous-dossier par client, à son lancement suivant. Les autres liens (site, recette, admin…) s'ajoutent à la main dans le fichier. La page d'accueil (Homepage) en fait le sous-groupe « Sites clients » d'Agence, avec `marque-pages/<Nom>.svg` comme pictogramme du client s'il existe (favicon ou logo du site, sinon une pastille aux initiales).

`client marque-pages "<Nom>"` (ou `--tous`) réécrit les liens des outils et garde les lignes ajoutées à la main. Les identifiants des outils changent à une réinstallation : relancer `client marque-pages --tous` après [donnees-fictives](donnees-fictives.md).

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Ses appels d'API sont dans `lib/agence_api.py`, partagés avec [donnees-fictives](donnees-fictives.md).

## Le retirer

Supprimer la commande. Les clients créés restent dans les outils.

## Liés

- Jetons : [jetons](jetons.md)
- Skill du Cadreur : `services/paperclip/skills/nouveau-client/`

[Retour à l'agence](../../README.md)
