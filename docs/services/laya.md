# Laya

<img src="logos/laya.png" width="32" alt=""> Site officiel : [nandhakishorm.github.io/laya](https://nandhakishorm.github.io/laya/)

## Ce que c'est

Moteur de décision libre (Apache 2.0), sans génération de texte : il répond en une seule passe à des questions typées sur un texte (`choice` parmi des options, `score` sur une échelle, `noul` oui ou non avec une probabilité). Rien à analyser en sortie, rien d'inventé. Usages : trier un ticket (service, urgence), router une demande, détecter un risque. Plus de 100 langues avec le modèle multilingue (322 M de paramètres, encodeur mmBERT). Ce n'est pas un agent conversationnel : il sert de premier filtre rapide avant un LLM ou un humain.

## Accès

| Depuis | Adresse |
|---|---|
| La machine serveur, les agents Paperclip (réseau de la machine) | `http://127.0.0.1:8060` |
| Autres machines (Tailscale) | `http://laya.agence.internal` |

API seule, sans interface. Jeton `API_KEY` de `~/services/laya/secrets.env`, en en-tête `Authorization: Bearer <jeton>` (sans jeton, `/health` répond seulement `{"status": "ok"}`). Décision : `POST /v1/systemone`, format décrit dans la [documentation HTTP](https://nandhakishorm.github.io/laya/http-api/).

## Installé comment

[`services/laya/compose.yaml`](../../services/laya/compose.yaml), lancé par `install.sh` de ce dépôt : image construite depuis le [`Dockerfile`](../../services/laya/Dockerfile) (Python 3.12, PyTorch en build CPU, `laya[serve]` figé). Seul le modèle multilingue est chargé, déchargé après 5 minutes sans requête, 6 fils de calcul au plus, mémoire plafonnée à 4 Go. Sur CPU : le GPU de la machine demanderait le NVIDIA Container Toolkit dans Docker.

## Où sont les données

`~/services/laya/modeles` : le cache Hugging Face du modèle, téléchargé à la première requête, régénérable. Pas de sauvegarde nécessaire.

## Le retirer

`bash install.sh --arreter laya`, `docker compose -p laya -f services/laya/compose.yaml down`, `docker image rm agence-laya:0.4.16`, `tailscale serve --http=8060 off`, puis supprimer `~/services/laya`.

[Retour à l'agence](../../README.md)
