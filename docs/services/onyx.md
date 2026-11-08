# Onyx

<img src="logos/onyx.jpg" width="32" alt=""> Site officiel : [onyx.app](https://onyx.app)

## Ce que c'est

Assistant de travail libre (MIT pour l'édition communautaire) : chat avec le LLM de son choix, branché sur les sources de l'équipe par des connecteurs (dépôts git, messagerie, documents, sites web…) qui sont indexés pour la recherche (RAG). Agents personnalisés, projets, fichiers déposés.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:8050` |
| Autres machines, téléphone (Tailscale) | `http://onyx.agence.internal` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf`, avec `.local` remplacé par `.example.com` (Onyx refuse les adresses en `.local`), soit `admin@outils.example.com` par défaut, mot de passe `ADMIN_PASSWORD` de `~/services/onyx/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Entrée sur invitation seulement sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`), réglage posé par `apres.sh`. Mails (invitations, réinitialisation du mot de passe) dans [Mailpit](mailpit.md).

## Contenu de l'agence

`python3 services/onyx/contenu.py [--actualiser] [modèle]` (relançable, ce qui existe est gardé ; `--actualiser` renvoie les fichiers des sources déjà indexées et relance leur indexation) :

- **interface en français** par défaut (réglage de l'espace ; chaque compte peut changer la sienne)
- **fournisseur LLM « Ollama »** : les modèles locaux de la machine, joints par le relais `passerelle-ollama` (`http://10.204.0.1:11434`), modèle par défaut `qwen3.5:4b` (petit, entier sur le GPU : une réponse avec recherche en 4 minutes environ ; `qwen3.5:9b`, plus précis sur les questions fines mais deux fois plus lent, se choisit dans la conversation), modèles locaux seulement (les modèles cloud payants sont écartés). Contexte plafonné à 8 192 tokens (le contexte par défaut du service ollama, réglé pour ménager le GPU portable), 16 384 pour le modèle par défaut et `qwen3.5:9b`, dont la recherche a besoin (les documents trouvés dépassent 8 192 tokens) : Onyx transmet à Ollama la taille de contexte déclarée du modèle, et celle d'origine (262 144 tokens pour Ministral et Qwen 3.5) a fait réserver plus de 12 Go de RAM, jusqu'à ce que le kernel tue Ollama. Relancer le script après un `ollama pull` met la liste à jour. Le pare-feu doit laisser passer le réseau d'Onyx, une fois : `sudo ufw allow from 10.204.0.0/24 to 10.204.0.1 port 11434,8888 proto tcp comment "Onyx vers Ollama et SearXNG"` (rappelé par `apres.sh` tant qu'il manque)
- **sources indexées** (Markdown seulement ; `--actualiser` après une modification de la doc, un fichier supprimé restant dans l'index) : *Référentiels officiels* (textes qui font foi), *Fiches de révision*, *Agence* (README, fiches, skills et règles de ce dépôt), *Environnement de dev* (dépôt installation : guides d'installation, logiciels de développement, IA, système, scripts maison, services auto-hébergés, réseau ; sans les agents personnels de `serveur/paperclip-perso` ni les loisirs). Rien des dossiers clients, de `carriere` ni des coffres
- **agents** : *Référent accessibilité* (critères RGAA et WCAG numérotés, correctif minimal), *Guide de l'agence* (outils, commandes, chaîne d'un ticket, avec le fichier source), *Coach de révision* (QCM corrigés à partir des fiches), *Guide de l'environnement* (récapitulatif du poste et des services, commandes prêtes à copier, dépannage en symptôme, cause, vérification, correctif, avec le fichier source)

## Installé comment

[`services/onyx/compose.yaml`](../../services/onyx/compose.yaml), lancé par `install.sh` de ce dépôt, d'après le compose officiel v5.0.1, images figées : serveur d'API, worker d'arrière-plan (indexation des connecteurs), interface web, deux serveurs de modèles (inférence et indexation), PostgreSQL, OpenSearch, Redis, nginx ([`nginx.conf`](../../services/onyx/nginx.conf), simplifié) et `passerelle-ollama` (socat sur le réseau de la machine, qui expose Ollama seulement sur la passerelle du réseau d'Onyx).

Écartés du compose officiel : le serveur MCP, l'interpréteur de code (il monte le socket Docker en root, donc la main sur la machine) et le stockage objet (fichiers rangés dans PostgreSQL, comme en mode Lite). Mémoire plafonnée par conteneur (`mem_limit`, 14,4 Go au total au plus, OpenSearch ramené à 1 Go de tas) : la machine porte aussi les autres outils. Si elle ne tient pas, le mode Lite officiel (`docker-compose.onyx-lite.yml`) retire OpenSearch, Redis, les serveurs de modèles et le worker, au prix des connecteurs et de la recherche.

## Où sont les données

`~/services/onyx/` : `postgres` (comptes, conversations, fichiers), `opensearch` (index), `file-system`, `modeles-inference` et `modeles-indexation` (modèles téléchargés, régénérables). Inclus dans la sauvegarde restic.

## Le retirer

`bash install.sh --arreter onyx`, `docker compose -p onyx -f services/onyx/compose.yaml down`, `tailscale serve --http=8050 off`, puis supprimer `~/services/onyx`.

## Liés

- Sources possibles : [Forgejo](forgejo.md), [Mattermost](mattermost.md), [Teable](teable.md)

[Retour à l'agence](../../README.md)
