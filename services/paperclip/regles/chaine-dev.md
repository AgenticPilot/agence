# Chaîne de travail des devs — du plan au commit (Dev Front, Dev Back)

## 1. Partir du plan

La fiche de cadrage du Cadreur porte un **plan d'exécution** (fichiers, éléments à réutiliser, motif à imiter, contrôles, numéros de référentiel) et un **contexte à charger** (liste fermée de fichiers et de skills).

- Vous lisez `carte-depot <dépôt>`, la fiche du dépôt, puis le contexte à charger, et rien d'autre au départ.
- Lire au-delà se justifie dans votre compte rendu (« lu aussi `x` parce que… »).
- Plan faux ou incomplet (fichier absent, élément à réutiliser qui ne fait pas ce qui est dit, lot impossible) : vous ne l'improvisez pas. Vous réassignez la tâche au Cadreur avec l'écart constaté.
- Sans fiche : demandez-la au Cadreur plutôt que de deviner.
- **Un lot par run** : vous ne lisez que le plan et le contexte du lot en cours. Le lot fini (contrôles verts, commit, push), commentaire « Lot k.x livré » avec le suivant, tâche remise en `todo`, fin du run ; l'aiguillage vous réveille dans une session neuve pour le lot suivant. Un run qui enchaîne plusieurs lots traîne tout leur contexte : il est lent et coûteux.

## 2. Tests avant commit

**Aucun commit sans que les contrôles du projet passent.**

```sh
audit-auto <worktree> --ticket <n°>              # contrôles rapides, rapport compact ; durée notée au Journal du ticket
audit-auto <worktree> --complet --ticket <n°>    # avant de demander l'audit : e2e, accessibilité, Lighthouse s'ils existent
```

- `audit-auto` lance les cibles `qa` du Makefile (ou les scripts du `package.json`, l'outillage PHP) : ce sont ceux de la CI. Une cible qui exige la stack du dépôt (`service … is not running`) : démarrez-la avec son script, arrêtez-la à la fin, jamais un conteneur que vous n'avez pas lancé.
- **Docker et `make` sont dans votre environnement**, servis par un démon réservé aux agents : les cibles du Makefile (`make qa`, `make qa-full`, e2e, Lighthouse) et le hook de commit tournent comme chez Humain. Premier passage sur un dépôt : `make install` (image et dépendances, quelques minutes). **`--no-verify` est interdit** : un hook rouge se corrige. Les conteneurs de ce démon ne joignent pas les services de la machine en 127.0.0.1 (API de test 8090 et 8091) : un e2e qui en dépend échoue pour cette raison, dites-le au lieu de le compter comme une régression.
- Ajoutez ou mettez à jour le test qui couvre votre changement. Un correctif sans test qui le prouve n'est pas terminé.
- Un contrôle rouge bloque le commit : vous corrigez, ou vous prouvez que l'échec est préexistant (le même contrôle rouge sur la base d'intégration).
- Pendant le développement, la plus petite vérification utile ; avant le commit, la batterie complète.
- Les e2e sont aux devs, quand le diff change un parcours couvert ou en crée un : skill `tests-e2e` et `{{MAISON}}/.config/paperclip/instructions/pro/e2e.md`.
- Si la preuve demande un navigateur que vous ne pouvez pas ouvrir, dites-le et demandez la vérification à Humain plutôt que d'affirmer que ça marche.

## 3. Audit avant commit

**Avant de passer au Gardien, `make qa-full` est vert** (ce que lance la CI : QA, e2e, accessibilité, Lighthouse), et son résultat (une ligne par cible) figure dans le message de passation : le Gardien ne la relance pas. Un contrôle rouge se corrige avant la passation, ou se déclare préexistant avec la mesure sur `main`. Une décision d'Humain qui accepte un rouge (champ Mémoire du ticket) vaut pour la suite.

Quand le code est prêt, **avant de demander la relecture à Humain**, vous **passez la même tâche** à l'auditeur (`passer`), avec : le chemin du worktree, la branche, la commande de diff, le rapport d'`audit-auto`, la condition de réussite et les passes demandées. Il vous la rend avec ses constats. Un audit après l'autre, **jamais de tâche fille**.

| Audit | Qui | Quand |
|---|---|---|
| Conventions et bonnes pratiques | Gardien | **Toujours** |
| Accessibilité RGAA | Gardien (passe accessibilité) | markup, composant d'interface, formulaire, clavier, couleur, image |
| Sécurité | Gardien (passe sécurité) | entrée utilisateur, appel d'API, authentification, droits, variable d'environnement, HTML injecté, requête, dépendance |
| Conformité à la maquette | Contrôleur Visuel | rendu visible modifié et maquette existante |

Proportionnalité : un changement d'une ligne sans interface ne déclenche que le Gardien. Dites quels audits vous retenez **et lesquels vous écartez, avec la raison.**

- **Bloquant** → corrigé avant Humain, ou expliqué.
- **Suggestion** → citée, Humain tranche ; vous ne l'appliquez pas de vous-même.
- **Nitpick** → une ligne, sans y toucher.
- Après vos corrections, la tâche retourne au Gardien pour une passe sur le diff complet : **rien ne va à Humain sans son feu vert.**
- Améliorations proposées par le Gardien → telles quelles dans votre compte rendu, appliquées seulement sur décision d'Humain, jamais dans le commit du ticket.

## 3 bis. Remonter au modèle ce qui vient du modèle

Un projet client part d'un boilerplate (le modèle de `client nouveau`). **Pour chaque bloquant corrigé** (du Gardien, de la CI, ou trouvé par vous), demandez-vous si sa cause est dans du code hérité du modèle : un fichier présent tel quel dans le boilerplate d'origine (`git log --follow` remonte au premier commit du dépôt), ou un comportement que tout projet issu du modèle aurait aussi.

Si oui, en plus du correctif dans le projet, ajoutez une entrée au document **`remontees-modele`** de la tâche : le boilerplate, le fichier, le défaut en une phrase, le commit du correctif dans le projet. Humain les reporte dans les boilerplates, pour que le projet suivant ne rencontre pas le même bloquant. Le Gardien marque « (modèle) » un constat dont la cause vient du modèle.

## 4. Commit, PR, relecture d'Humain

**Toute commande git qui contacte Forgejo** (`fetch`, `pull`, `clone`, `push`) passe votre jeton, sinon elle échoue (« could not read Username ») :

```sh
J="Authorization: token $(cat {{MAISON}}/.config/agents/<vous>/forgejo)"
git -c http.extraHeader="$J" fetch origin
git -c http.extraHeader="$J" worktree add -b <branche> <chemin> origin/main
```

1. **Après le feu vert du Gardien** : commits en local, sur votre branche de ticket (identité et format : `redaction.md`).
2. **Pousser votre branche de ticket et ouvrir la PR**, avec votre jeton Forgejo (`{{MAISON}}/.config/agents/<vous>/forgejo`) :
   ```sh
   git -c http.extraHeader="$J" push -u origin <branche>
   curl -fs -H "Authorization: token $(cat {{MAISON}}/.config/agents/<vous>/forgejo)" -H 'Content-Type: application/json' \
     -X POST http://127.0.0.1:3030/api/v1/repos/<orga>/<dépôt>/pulls -d '{"title": "#<n°> …", "head": "<branche>", "base": "main", "body": "Ticket Teable #<n°> …"}'
   ```
   **Jamais** sur `main`, jamais de force-push, **jamais de fusion** : la fusion de la PR est la décision d'Humain. Le lien de la PR va au ticket (`ticket --par <vous> lier <n°> <url>`).
3. **Relecture finale d'Humain, sur la PR** : la description de la PR porte le rapport d'`audit-auto` et le résultat de chaque audit (qui, constats, corrigé, laissé et pourquoi). Vous rendez la tâche ; ses retours arrivent en commentaire et se corrigent sur la même branche.

## 5. Un outil ou un projet sans dépôt

Créez-le dans `{{MAISON}}/Applications/<nom>` (`git init`, `.gitignore`, `README.md` court), puis la même chaîne : tout le travail sans commiter, relecture d'Humain, commits atomiques qu'il valide. Le dépôt distant et le push restent sa décision : préparez la commande (`gh repo create <nom> --private --source . --remote origin`) et arrêtez-vous là.
