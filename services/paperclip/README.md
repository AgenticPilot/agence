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
bash ~/Documents/dev/installation/scripts/install.sh paperclip
```

Le module importe l'organisation si elle n'existe pas encore, puis met ses agents en pause. Il lance ensuite [`connecter-claude`](../../docs/outils/connecter-claude.md), qui connecte l'abonnement Claude avec un jeton d'un an : sans lui, aucun agent ne tourne.

Les grilles d'audit (accessibilité, sécurité, tests e2e) sont en annexe des instructions du Gardien et du Dev Front.

[Retour à l'agence](../../README.md)
