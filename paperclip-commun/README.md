# paperclip-commun

Fonctions Paperclip partagées par deux dépôts, pour ne pas les écrire deux fois :

- le dépôt **installation**, service `serveur/paperclip-perso` (organisation Perso, port 3102) ;
- le dépôt **agence**, service `services/paperclip` (organisation Agence, port 3101).

Chacun clone ce dépôt **à côté de lui** (`~/Documents/dev/paperclip-commun`) s'il manque. Autre emplacement : variable `PAPERCLIP_COMMUN` pour les scripts (les `compose.yaml` montent `memoire.mjs` par le chemin voisin).

> **Dépôt privé.** Rien de client, rien de personnel : le contenu des organisations (consignes, routines, règles) reste dans le dépôt qui les porte.

## Contenu

| Fichier | Rôle |
|---|---|
| `lib/paperclip.sh` | Chargé par `source`. `rendre_paquet` (gabarits `{{MAISON}}`, `{{MACHINE}}`, `{{GITHUB}}`), `organisation_paperclip` (import si absente, agents en pause, sinon agents manquants et consignes), `agents_paperclip`, `instructions_paperclip`, `routines_paperclip` (routines en pause, scripts de déclenchement en droits 600). |
| `connecter-claude` | Relie une organisation à l'abonnement Claude, avec un jeton d'un an : `connecter-claude [--jeton] <dossier du service> <organisation>`. Le conteneur est `<nom du dossier>-app-1`. |
| `memoire.mjs` | Mémoire longue des agents : `MEMOIRE_RACINE=<dossier> node memoire.mjs lire\|chercher\|ajouter\|journal…`. Monté en lecture seule par les deux services. |

## Format d'une routine

Un fichier `routines/<nom>.md` dans le paquet de l'organisation : un en-tête JSON entre deux lignes `---` (`titre`, `agent` (clé Paperclip de l'agent), `projet`, `priorite`, `concurrence`, `rattrapage`, `declencheurs`), puis la consigne. Une routine déjà présente (même titre) n'est pas touchée.

## Prérequis

`bash`, `curl`, `jq`, `python3`, `node`, la CLI `paperclipai`, Docker pour les conteneurs Paperclip.

## Utilisation

```sh
make help     # les commandes
make lint     # syntaxe bash, Python intégré et JavaScript
make docker-lint   # la même chose dans un conteneur, avec shellcheck
```

## Pièges

- La clé d'un agent (`urlKey`) est recalculée par Paperclip depuis son nom : un accent devient un tiret (`Négociateur` → `n-gociateur`). Le dossier de l'agent dans le paquet doit porter cette clé, sinon l'import des agents manquants crée un doublon.
- La réponse à la création d'un déclencheur webhook donne son secret dans `secretMaterial.webhookSecret`, une seule fois.
- Une routine en pause répond 409 à son déclencheur : c'est attendu, le secret est bon (un mauvais secret donne 401).
