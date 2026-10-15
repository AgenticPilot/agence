# connecter-claude

## Ce que c'est

Relie l'organisation Agence de Paperclip à l'abonnement Claude, avec un jeton valable un an, sans rien copier-coller. Il faut deux connexions dans le navigateur, parce que Paperclip vérifie une connexion d'abonnement par l'API de consommation d'Anthropic, et que cette API refuse (403) les jetons longue durée de `claude setup-token` :

1. `claude auth login` dans le conteneur : Paperclip lit ce compte connecté, le vérifie et crée la connexion « Anthropic », partagée par toute l'organisation ;
2. `claude setup-token` dans le conteneur : le jeton longue durée, lu directement à l'écran, remplace dans le secret de la connexion (`ai-<grant>`) le jeton de courte durée de l'étape 1.

Ensuite, chaque agent est relié à la connexion (`runtimeConfig.aiConnection`), la session de l'étape 1 est effacée de `~/services/paperclip/.claude`, et un essai à vide (test d'environnement de Paperclip) vérifie qu'un agent démarre.

Relançable : une connexion qui existe est gardée, et les agents sont reliés de nouveau. `connecter-claude --jeton` renouvelle seulement le jeton, à faire chaque année.

## Installé comment

Script maison : `outils/connecter-claude` est un relais vers le `connecter-claude` du dépôt `paperclip-commun` (cloné à côté de ce dépôt), partagé avec le Paperclip perso du dépôt installation ; lien symbolique dans `~/.local/bin`. Lancé par `install.sh` après l'import de l'organisation, quand l'installation tourne dans un terminal ; sinon, à lancer à la main. Passe par `sudo docker exec` et l'API locale de Paperclip.

## Le retirer

Supprimer la commande. La connexion reste dans Paperclip (Réglages > Connexions IA).

## Liés

- Organisation : [Paperclip](../../services/paperclip/README.md)

[Retour à l'agence](../../README.md)
