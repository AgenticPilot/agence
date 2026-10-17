# vues-clients

## Ce que c'est

Une vue partagée [Teable](../services/teable.md) par client, « Client · <Nom> » : ses seuls tickets (filtre de vue), sans les champs internes (marqués `interne` dans `donnees/teable/fields.json` : Mémoire, Cadrage, Journal, Tâche Paperclip, liens internes…), en lecture seule et protégée par un mot de passe. Le client y suit l'avancement, lit les questions de l'agence (statut « Retour client »), les spécifications, les critères d'acceptation, le temps estimé et passé. Vérifié le 17/10 : un champ masqué n'apparaît pas dans la réponse du partage, et une recherche ou un filtre qui le vise est refusé ; le partage n'inclut jamais les champs masqués (`includeHiddenField` faux). `--liste` affiche adresses et mots de passe.

Le client ne peut pas écrire dans une vue partagée : ses réponses passent par Humain, qui les saisit dans le champ « Réponses » et met le ticket en « Retour agence » ; l'aiguillage les transmet alors à l'agent.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Relançable : vues et mots de passe gardés, nouveaux champs internes masqués.

## Où sont les fichiers

`~/.config/agence/partages-clients.json` (droits 600) : adresse et mot de passe de chaque vue, à transmettre au client.

## Le retirer

Supprimer les vues « Client · … » dans Teable (le lien cesse de fonctionner), la commande et son lien.

## Liés

- Écrit dans : Teable (vues, partages)
- Tourne avec : Python 3

[Retour à l'agence](../../README.md)
