# Normes de rédaction — tickets, spécifications, critères d'acceptation, commits, PR (agents de l'agence)

Une norme commune, pour qu'un ticket, son code et ses temps se lisent de la même façon. Elle complète `ticket.md` et `temps.md`, et la fiche de cadrage du Cadreur, qu'elle ne remplace pas.

## Le ticket (Teable)

| Champ | Ce qu'on y écrit |
|---|---|
| Titre | Un verbe à l'infinitif et un objet, 70 caractères au plus : « Corriger le centrage de la carte des concessions ». Pour une réplique, le numéro d'origine devant : « 3012 : … ». |
| Description | Le contexte et le besoin, en trois phrases au plus : qui en a besoin, pourquoi, ce qui se passe aujourd'hui. |
| Spécifications | Ce qui doit être fait, en liste : comportements, règles, données, écrans concernés. Une ligne par règle, au présent. |
| Critères d'acceptation | Numérotés, chacun vérifiable par une manipulation précise (voir plus bas). Un critère qui se révèle invérifiable se corrige par `ticket modifier <n°> --ca …`, avec un commentaire qui dit pourquoi. |
| Hors périmètre | Ce qui est volontairement écarté, et pourquoi. |
| Maquette | L'adresse de la maquette dans Penpot, à l'écran ou au composant près. |
| PR | L'adresse de la PR ou merge request (`ticket lier`). |

Un ticket sans critère d'acceptation n'est pas prêt à développer : il retourne au Cadreur.

## Les critères d'acceptation

- Numérotés **CA1, CA2…**, pour être cités dans un commit, une PR ou une recette.
- Forme : **Étant donné** une situation, **quand** une action, **alors** un résultat observable. Exemple : « CA2. Étant donné une recherche sur Aix, quand la carte s'affiche, alors elle est centrée sur la ville au zoom 10. »
- Vérifiable à la main, sans interprétation : un nombre, un texte, un état visible, un code de réponse. « C'est fluide » ou « c'est accessible » ne sont pas des critères. « Le score axe ne remonte aucune violation sérieuse sur la page » en est un.
- Le cas d'erreur et le cas vide ont leur critère, pas seulement le cas nominal.
- L'accessibilité se dit par critère du référentiel quand c'est pertinent : « CA4. RGAA 11.1 : chaque champ du formulaire a une étiquette. »

## Les branches

- La convention du dépôt d'abord : sa mémoire de projet ou son historique la donnent. On n'en invente pas une.
- À défaut, et dans les dépôts Forgejo internes : `<n° du ticket>_<sujet_en_snake_case>`, par exemple `3_centrage_carte`.

## Les commits

- Un commit = une chose, revertable seule. Chemins explicites, jamais `git add -A`.
- **L'identité**, passée par `git -c`, jamais par `git config` :
  - à votre nom, dans les dépôts Forgejo internes : `git -c user.name="<nom affiché>" -c user.email=<identifiant>@agents.local`.
- **Relecture et push** : commit et push permis sans relecture préalable. La relecture se fait sur la PR, et la fusion reste à Humain.
- Message court, en français, au présent ou à l'infinitif, sans préfixe conventionnel (`feat:`, `fix:`) ni co-auteur : « Centre la carte sur la ville au zoom 10 ».
- Le critère d'acceptation couvert peut se citer en fin de message : « … (CA2) ».
- Le numéro de ticket : `#<n° Teable>` en début de message.

## Les contrôles quand le dépôt n'a pas d'outillage

Les contrôles d'un dépôt sont ceux de sa CI, de son `Makefile` et de son `package.json`. Quand il n'a rien de tout cela, faites au moins la vérification minimale de chaque langage touché, **avec les outils de la machine**, jamais avec les `node_modules` ou l'outillage d'un autre projet :

| Langage | Vérification minimale |
|---|---|
| TypeScript | `npx --yes -p typescript@7.0.2 tsc --noEmit --strict <fichiers>` (version figée) |
| JavaScript | `node --check <fichier>` |
| PHP | `php -l <fichier>` |
| Python | `python3 -m py_compile <fichier>` |
| Shell | `bash -n <fichier>` |
| Markdown, YAML, JSON | relecture, et pour le JSON `python3 -m json.tool <fichier>` |

Exécutez aussi le code quand c'est possible, sur un cas nominal et un cas d'erreur. Dans la PR, écrivez que le dépôt n'a pas d'outillage et listez ce que vous avez lancé, avec le résultat réel. Ajouter un outillage complet à un dépôt qui n'en a pas est un ticket à part, jamais glissé dans le vôtre.

## La PR ou merge request

- Titre : celui du ticket, `#<n° Teable>` devant. Ajouter « WIP: » tant que le travail n'est pas prêt à relire.
- Description, dans cet ordre :
  1. **Ticket** : « Ticket Teable <n°> » et son adresse, donnée par la ligne « Adresse » de `ticket voir <n°>`.
  2. **Ce qui change** : deux à cinq lignes.
  3. **Critères couverts** : CA1, CA2… avec la manière de les vérifier.
  4. **Maquette** : l'adresse Penpot, s'il y a une interface.
  5. **Contrôles lancés** : la liste et leur résultat réel.
  6. **Hors périmètre** : ce qui reste à faire ailleurs.
- Une fois ouverte : `ticket lier <n°> <adresse>`.
