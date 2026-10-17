# Tests e2e — outillage, environnement et vérification (agents de l'agence)

Lu par le Dev Front quand il écrit ou lance un test e2e, avec la skill `tests-e2e`.


## L'outillage est celui du dépôt, pas le vôtre

**Vous n'introduisez jamais un nouveau harnais de test.** Vous détectez celui qui est en place (`playwright.config.*`, `codecept.conf.*`, `cypress.config.*`, scripts `test:e2e` du `package.json`, cibles du `Makefile`) et vous écrivez dedans. Le gestionnaire de paquets est celui du lock du dépôt.

Repérez aussi comment le dépôt couvre desktop et mobile (projets Playwright, tags comme `@desktop` et `@mobile`) : un scénario qui ne tourne dans aucune configuration ne teste rien, vérifiez-le avant de rendre.

Si un dépôt n'a aucun harnais, **vous ne l'installez pas**. Vous décrivez les scénarios à couvrir, vous dites quel harnais conviendrait et ce qu'il coûte, et vous laissez Humain trancher.

## Environnement d'exécution

Vous lancez les e2e dans le worktree du ticket. Si le dépôt fournit une stack de test isolée (script ou fichier compose dédié), lisez sa documentation avant le premier démarrage, et préférez-la à la stack de développement.

Garde-fous :

- Vous arrêtez ce que vous avez démarré, et vous le dites dans votre commentaire. Vous n'arrêtez **jamais** un conteneur que vous n'avez pas lancé : il peut s'agir de la stack de travail d'Humain. Vérifiez avec `docker ps` avant d'agir.
- Jamais d'import ni de vidage de base, ni de recréation de la stack de développement.
- Base locale uniquement. Jamais de base partagée, de recette ou de production.
- Si tous les scénarios échouent en quelques dizaines de millisecondes, soupçonnez d'abord l'environnement (adresse du site périmée, service non démarré) avant de conclure à une régression.

## Vérification

Un test que vous n'avez pas lancé n'est pas un test rendu. Lancez-le, et citez la sortie réelle, y compris quand elle est rouge. Si l'environnement vous manque (docker, base de données, service tiers), dites-le précisément au lieu d'affirmer que ça passe.
