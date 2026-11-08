# Open WebUI

<img src="logos/open-webui.png" width="32" alt=""> Site officiel : [openwebui.com](https://openwebui.com)

## Ce que c'est

Interface de discussion façon ChatGPT pour les modèles qui tournent sur la machine : ceux d'Ollama, et ceux de LM Studio quand son serveur est lancé. Rien ne sort de la machine, pas d'abonnement. Historique, dossiers, documents joints à une conversation, comparaison de deux modèles côte à côte.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur | `http://localhost:8093` |
| Autres machines, téléphone (Tailscale) | `http://ia-locale.agence.internal` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf`, mot de passe `ADMIN_PASSWORD` de `~/services/ia-locale/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Inscriptions fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`), réglage posé par `apres.sh` ; un compte inscrit attend alors la validation de l'administrateur. Open WebUI n'envoie pas de mail.

## Les modèles

- **Ollama** (`127.0.0.1:11434`) : les modèles locaux, téléchargés par `ollama pull`, apparaissent d'eux-mêmes. Ollama sert uniquement au local : les modèles en ligne passent par OpenRouter. Lesquels garder sur cette machine : fiche Ollama du dépôt installation.
- **LM Studio** (`127.0.0.1:1234`) : lancer son serveur (`lms server start`, ou l'onglet *Developer* de l'application) ; ses modèles chargés apparaissent dans la liste. Sans serveur, la connexion reste simplement vide.

- **OpenRouter** (`https://openrouter.ai/api/v1`) : des centaines de modèles en ligne (Claude, GPT, Gemini, DeepSeek, Kimi…), payants au token, et quelques-uns gratuits (suffixe `:free`, nombre de requêtes limité). Clé `OPENROUTER_API_KEY` à ajouter à la main dans `~/services/ia-locale/secrets.env` (créée sur openrouter.ai, plafond de crédit conseillé). Selon le fournisseur, surtout pour les modèles gratuits, les requêtes peuvent être gardées ou servir à l'entraînement : jamais de code ni de données client. Open WebUI garde ses connexions en base dès le premier démarrage : sur une installation existante, une clé ajoutée ensuite se branche dans *Réglages admin*, *Connexions*.

## Installé comment

[`services/ia-locale/compose.yaml`](../../services/ia-locale/compose.yaml), lancé par `install.sh` de ce dépôt : image `ghcr.io/open-webui/open-webui` en variante *slim* (modèles d'embedding téléchargés à la demande), version figée, télémétrie coupée. Réseau de la machine, écoute en `127.0.0.1:8093` : Ollama et LM Studio n'écoutent qu'en local. Distinct de l'Open WebUI personnel du dépôt installation (port 8080), pour que l'agence reste autonome.

## Où sont les données

`~/services/ia-locale/data` (base, conversations, documents joints). Inclus dans la sauvegarde restic.

## Le retirer

`bash install.sh --arreter ia-locale`, `docker compose -p ia-locale -f services/ia-locale/compose.yaml down`, `tailscale serve --http=8093 off`, puis supprimer `~/services/ia-locale`.

## Liés

- Modèles : Ollama (dépôt installation, `logiciels/ia/ollama.md`)
- Même usage, pour les sources de l'agence : [Onyx](onyx.md)

[Retour à l'agence](../../README.md)
