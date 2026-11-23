# Agence

L'organisation de travail : production de tickets front et back, maquettes, relecture, contrôle visuel et exploration des dépôts.

Paquet exporté de Paperclip puis anonymisé : aucun client, aucun collègue, aucun secret. Les agents sont importés en pause.

## Agents

| Agent | Prénom et rôle | Rend compte à |
|---|---|---|
| [Cadreur](agents/cadreur/AGENTS.md) | Camille · Cadreur de tickets front-end | Humain |
| [Contrôleur Visuel](agents/contr-leur-visuel/AGENTS.md) | Charlie · Contrôle visuel contre la maquette | Gardien |
| [Dev Back](agents/dev-back/AGENTS.md) | Lou · Développeur back-end | Cadreur |
| [Dev Front](agents/dev-front/AGENTS.md) | Sacha · Développeur front-end | Cadreur |
| [Explorateur](agents/explorateur/AGENTS.md) | Noam · Explorateur des dépôts | Cadreur |
| [Gardien](agents/gardien/AGENTS.md) | Dominique · Gardien des conventions | Cadreur |
| [Graphiste](agents/graphiste/AGENTS.md) | Alix · Maquettes Penpot | Cadreur |

## Projets

Un projet par client, créé par [`client nouveau`](../../docs/outils/client.md) ou par [`donnees-fictives`](../../docs/outils/donnees-fictives.md) : son espace de travail est le dépôt Forgejo du client.

## L'importer

```sh
bash ~/Documents/03-ressources/docs/installation/scripts/install.sh paperclip
```

Le module importe l'organisation si elle n'existe pas encore, puis met ses agents en pause.

Les agents tournent sur un **modèle local**, sans compte Claude : adaptateur `pi_local` (pi 0.74.0 dans l'image, `Dockerfile`) et Colibri de la machine (`PAPERCLIP_PI_PROVIDERS` dans `compose.yaml`), réveillé à la demande sur `127.0.0.1:8400` par le module `installeurs` du dépôt installation. Runs limités à une heure, les uns après les autres sur un seul moteur ; le Cadreur découpe les lots en conséquence. Pour changer de moteur sans réinstaller : [`modele-agents`](../../docs/outils/modele-agents.md) (`modele-agents claude` ou `modele-agents local`, pour tous les agents ou ceux qu'on nomme). Pour que le passage sur Claude survive à une réinstallation : `type: "claude_local"` et son modèle dans `.paperclip.yaml` ; l'installation lance alors [`connecter-claude`](../../docs/outils/connecter-claude.md).

Les grilles d'audit (accessibilité, sécurité, tests e2e) sont en annexe des instructions du Gardien et du Dev Front.

[Retour à l'agence](../../README.md)
