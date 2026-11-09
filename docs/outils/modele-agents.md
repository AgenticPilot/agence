# modele-agents

## Ce que c'est

Change le moteur des agents Paperclip de l'agence en une commande, dans un sens comme dans l'autre :

```
modele-agents                                  # état : adaptateur et modèle de chaque agent
modele-agents local                            # tous les agents sur le modèle local (pi et Colibri)
modele-agents claude                           # tous les agents sur l'abonnement Claude, modèle opus
modele-agents claude --modele sonnet Cadreur "Dev Front"   # seulement ces agents, modèle sonnet
modele-agents local Graphiste                  # un seul agent revient au local
```

Un agent se nomme par son nom affiché ou son urlKey (`dev-front`). Sans nom : tous les agents.

**Retour au local d'un agent passé sur Claude** : l'API de Paperclip ne sait pas détacher une connexion IA. Elle remet la connexion quand la requête l'omet, refuse une connexion vide ou nulle, et aucun type de connexion n'accepte `pi_local` (422 « Select an AI connection compatible with the new harness and model »). `local` retire donc la connexion dans la base embarquée de Paperclip (`runtime_config`, par `docker exec` dans `paperclip-app-1`, port 54329), puis passe par l'API comme d'habitude. `claude` la recrée à chaque passage. À revérifier après une mise à jour de Paperclip.

- **local** : remet l'adaptateur, le modèle, le délai d'un run et l'environnement écrits dans [`services/paperclip/.paperclip.yaml`](../../services/paperclip/.paperclip.yaml) (`pi_local`, Colibri), et retire les réglages propres à Claude (effort, plafond de tours, commandes sans demande d'autorisation).
- **claude** : adaptateur `claude_local`, modèle `opus` par défaut (`sonnet` ou `haiku` avec `--modele` ; Paperclip n'accepte que ces alias), effort `medium`, 120 tours par run, commandes lancées sans demande d'autorisation, et lien explicite vers la connexion Anthropic de l'organisation. Sans ce lien, Paperclip répond `422 ai_connection_default_missing`.

Les consignes, les skills et la mémoire des agents ne changent pas. Seul le moteur change.

## Avant de passer sur Claude

La connexion Anthropic doit exister et être connectée : [`connecter-claude`](connecter-claude.md) la crée (deux connexions dans le navigateur, une fois par an pour le jeton). Sans elle, `modele-agents claude` s'arrête et le dit. Pour vérifier qu'un agent démarre, Paperclip a un essai à vide (Réglages > Connexions IA, ou l'essai de fin de `connecter-claude`).

Le mode auto de Claude Code refuse de lancer `modele-agents claude` lui-même (agents qui exécutent sans demander d'autorisation) : c'est à Kewin de le lancer.

## Ce qui reste la référence

`.paperclip.yaml` : une réinstallation (`install.sh paperclip`, réglages repris par `reglages_paperclip`) remet les agents sur ce qu'il décrit, donc sur le modèle local. Pour un passage durable sur Claude, modifier `.paperclip.yaml`, comme le dit le [README de Paperclip](../../services/paperclip/README.md).

## Installé comment

Script Python du dépôt (`outils/modele-agents`), lien dans `~/.local/bin` posé par `install.sh`. Passe par l'API locale de Paperclip (`PAPERCLIP_API`, par défaut `http://127.0.0.1:3101/api`).

## Liés

- [connecter-claude](connecter-claude.md)
- Organisation : [Paperclip](../../services/paperclip/README.md)

[Retour à l'agence](../../README.md)
