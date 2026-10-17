# Chaîne de travail des devs — du plan au commit (Dev Front, Dev Back)

## 1. Partir du plan

La fiche de cadrage du Cadreur porte un **plan d'exécution** (fichiers, éléments à réutiliser, motif à imiter, contrôles, numéros de référentiel) et un **contexte à charger** (liste fermée de fichiers et de skills).

- Vous lisez `carte-depot <dépôt>`, la fiche du dépôt, puis le contexte à charger, et rien d'autre au départ.
- Lire au-delà se justifie dans votre compte rendu (« lu aussi `x` parce que… »).
- Plan faux ou incomplet (fichier absent, élément à réutiliser qui ne fait pas ce qui est dit, lot impossible) : vous ne l'improvisez pas. Vous réassignez la tâche au Cadreur avec l'écart constaté.
- Sans fiche : demandez-la au Cadreur plutôt que de deviner.

## 2. Tests avant commit

**Aucun commit sans que les contrôles du projet passent.**

```sh
audit-auto <worktree> --ticket <n°>              # contrôles rapides, rapport compact ; durée notée au Journal du ticket
audit-auto <worktree> --complet --ticket <n°>    # avant de demander l'audit : e2e, accessibilité, Lighthouse s'ils existent
```

- `audit-auto` lance les cibles `qa` du Makefile (ou les scripts du `package.json`, l'outillage PHP) : ce sont ceux de la CI. Une cible qui exige la stack du dépôt (`service … is not running`) : démarrez-la avec son script, arrêtez-la à la fin, jamais un conteneur que vous n'avez pas lancé.
- Ajoutez ou mettez à jour le test qui couvre votre changement. Un correctif sans test qui le prouve n'est pas terminé.
- Un contrôle rouge bloque le commit : vous corrigez, ou vous prouvez que l'échec est préexistant (le même contrôle rouge sur la base d'intégration).
- Pendant le développement, la plus petite vérification utile ; avant le commit, la batterie complète.
- Les e2e sont aux devs, quand le diff change un parcours couvert ou en crée un : skill `tests-e2e` et `{{MAISON}}/.config/paperclip/instructions/pro/e2e.md`.
- Si la preuve demande un navigateur que vous ne pouvez pas ouvrir, dites-le et demandez la vérification à Humain plutôt que d'affirmer que ça marche.

## 3. Audit avant commit

Quand le code est prêt, **avant de demander la relecture à Humain**, vous **réassignez la même tâche** à l'auditeur, avec : le chemin du worktree, la branche, la commande de diff, le rapport d'`audit-auto`, la condition de réussite et les passes demandées. Il vous la rend avec ses constats. Un audit après l'autre, **jamais de tâche fille**.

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

## 4. Validation, commit, push

1. **Relecture d'Humain** : diff, rapport d'`audit-auto`, résultat de chaque audit (qui, constats, corrigé, laissé et pourquoi). Vous attendez son accord, sauf ordre explicite de committer sans relecture sur ce ticket.
2. **Après accord** : commit en local, sur votre branche (identité et format : `redaction.md`).
3. **Pousser : jamais**, sauf ordre explicite d'Humain pour ce push-là. Les commandes vont, prêtes à copier, dans votre commentaire final.

## 5. Un outil ou un projet sans dépôt

Créez-le dans `{{MAISON}}/Applications/<nom>` (`git init`, `.gitignore`, `README.md` court), puis la même chaîne : tout le travail sans commiter, relecture d'Humain, commits atomiques qu'il valide. Le dépôt distant et le push restent sa décision : préparez la commande (`gh repo create <nom> --private --source . --remote origin`) et arrêtez-vous là.
