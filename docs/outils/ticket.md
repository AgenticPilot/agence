# ticket

## Ce que c'est

Tickets de production dans [Teable](../services/teable.md) en ligne de commande : lister, voir, créer, changer le statut, assigner, commenter. La table est « Tickets », dans la base « Production » de l'espace « Agence » : titre, numéro, client, statut (À faire, En cours, En relecture, Fait), priorité, assigné à (Humain ou un agent), description, échéance, temps estimé, avec une vue kanban par statut. Les champs se corrigent après création (`ticket modifier N --ca … --specs …`). `ticket voir` affiche aussi l'adresse du ticket, à citer dans la PR. Le champ « Mémoire » garde le savoir des agents propre au ticket, une ligne datée et signée par `ticket memoire N "…" --agent A`. Chaque ticket est lié à sa PR (champ « PR », par `ticket lier`), à sa maquette (champ « Maquette », par [maquette](maquette.md)) et à ses temps Kimai (temps dont la description commence par `#<numéro>`, additionnés dans « Temps passé (h) » par `ticket synchro`). Les agents Paperclip s'en servent pour suivre leurs tickets ; `ticket --par <agent>` réduit l'écriture au périmètre d'un agent (champs de spec, commentaire signé, maquette, sur un ticket qui lui est assigné), le reste restant à moi. Statuts : À faire, Cadrage, Retour client, Retour agence, Devis à valider, En cours, En relecture, Itération validée (projet en itérations : acompte et itération suivante, voir [aiguillage](aiguillage.md)), Validé client, Fait. Champs visibles du client (vue partagée, voir [vues-clients](vues-clients.md)) : Questions, Réponses, spécifications… ; internes : Cadrage, Journal, Mémoire, liens. Le champ « Tâche Paperclip » est écrit par l'[aiguillage](aiguillage.md) (`ticket lier N --tache`). `ticket aide` liste les commandes. `--apres N` (à `creer` et `modifier`) chaîne un ticket derrière le ticket N : l'[aiguillage](aiguillage.md) ne le lance qu'après la validation du N. Avec `--par <agent>`, l'outil prend le jeton Teable de l'agent (`~/.config/agents/<agent>/teable`, créé par [jetons](jetons.md)) : ses commentaires et ses modifications portent son nom dans Teable.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` ; jetons dans `~/.config`, revenus avec sa sauvegarde. Le jeton est créé par [jetons](jetons.md) dans `~/.config/teable/jeton`, droits 600.

## Où sont les fichiers

`~/.local/bin/ticket`, jeton `~/.config/teable/jeton`. Teable par défaut sur `http://127.0.0.1:8040`, une autre machine par la variable `TEABLE_URL`, une autre table par `TEABLE_TABLE`. Liens Teable et Kimai écrits avec le nom MagicDNS de la machine (`TEABLE_LIEN`, `KIMAI_LIEN`).

## Le retirer

Supprimer la commande, le jeton, et révoquer le jeton dans Teable.

## Liés

- Écrit dans : [Teable](../services/teable.md)
- Voir aussi : [temps](temps.md), pour chronométrer le travail d'un ticket dans Kimai
- Lit aussi : [Kimai](../services/kimai.md) pour `ticket synchro`, avec le jeton `~/.config/kimai/jeton`
- PR de démonstration : organisation « agence » de [Forgejo](../services/forgejo.md), dépôts fictifs aux noms masqués (rrc, repamoto…), PR ouvertes par les agents
- Voir aussi : [maquette](maquette.md), [facture](facture.md)
- Tourne avec : `curl` et jq (dépôt installation, `logiciels/developpement/jq.md`)

[Retour à l'agence](../../README.md)
