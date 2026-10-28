# Onyx

<img src="logos/onyx.jpg" width="32" alt=""> Site officiel : [onyx.app](https://onyx.app)

## Ce que c'est

Assistant de travail libre (MIT pour l'édition communautaire) : chat avec le LLM de son choix, branché sur les sources de l'équipe par des connecteurs (dépôts git, messagerie, documents, sites web…) qui sont indexés pour la recherche (RAG). Agents personnalisés, projets, fichiers déposés.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:8050` |
| Autres machines, téléphone (Tailscale) | `http://<machine>:8050` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf`, mot de passe `ADMIN_PASSWORD` de `~/services/onyx/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Les inscriptions restent ouvertes aux appareils du réseau Tailscale : les restreindre dans *Admin*, *Utilisateurs* si besoin.

À faire dans l'interface au premier lancement : choisir un fournisseur de LLM (*Admin*, *LLM*), puis ajouter les connecteurs.

## Installé comment

[`services/onyx/compose.yaml`](../../services/onyx/compose.yaml), lancé par `install.sh` de ce dépôt, d'après le compose officiel v5.0.1, images figées : serveur d'API, worker d'arrière-plan (indexation des connecteurs), interface web, deux serveurs de modèles (inférence et indexation), PostgreSQL, OpenSearch, Redis et nginx ([`nginx.conf`](../../services/onyx/nginx.conf), simplifié).

Écartés du compose officiel : le serveur MCP, l'interpréteur de code (il monte le socket Docker en root, donc la main sur la machine) et le stockage objet (fichiers rangés dans PostgreSQL, comme en mode Lite). Mémoire plafonnée par conteneur (`mem_limit`, 14,4 Go au total au plus, OpenSearch ramené à 1 Go de tas) : la machine porte aussi les autres outils. Si elle ne tient pas, le mode Lite officiel (`docker-compose.onyx-lite.yml`) retire OpenSearch, Redis, les serveurs de modèles et le worker, au prix des connecteurs et de la recherche.

## Où sont les données

`~/services/onyx/` : `postgres` (comptes, conversations, fichiers), `opensearch` (index), `file-system`, `modeles-inference` et `modeles-indexation` (modèles téléchargés, régénérables). Inclus dans la sauvegarde restic.

## Le retirer

`bash install.sh --arreter onyx`, `docker compose -p onyx -f services/onyx/compose.yaml down`, `tailscale serve --http=8050 off`, puis supprimer `~/services/onyx`.

## Liés

- Sources possibles : [Forgejo](forgejo.md), [Mattermost](mattermost.md), [Teable](teable.md)

[Retour à l'agence](../../README.md)
