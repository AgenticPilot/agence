---
name: git-workflow
description: Workflow git — créer une branche à jour, rebaser, et surtout vérifier qu'une branche n'est pas déjà réintégrée avant un force-push. À charger avant tout force-push, tout rebase, toute reprise d'une branche ancienne ou partiellement mergée, et quand `git branch --merged` semble contredire l'état réel du dépôt (symptôme classique d'un squash-merge).
---

# Workflow git

Agnostique du langage et du framework. Les commandes supposent une branche d'intégration
nommée `master` — remplacer par `main` selon le dépôt.

## Créer sa branche

**`pull` d'abord, brancher ensuite.** Partir d'une branche d'intégration périmée produit des
conflits de rebase évitables et fait travailler sur du code déjà remplacé.

```sh
git checkout master
git pull                      # ← jamais sauter cette ligne
git checkout -b MA_BRANCHE
```

Nommage : `<n° ticket>_<sujet_en_snake_case>` (ex. `2919_countdown_widget`). Si la tâche n'a pas
de ticket, le demander plutôt que d'inventer un nom.

Sur un dépôt où la branche d'intégration est protégée, brancher avec `--no-track` pour éviter
qu'un `git push` nu ne vise l'amont.

## Rebaser

```sh
git checkout master && git pull
git checkout MA_BRANCHE
git rebase master
# en cas de conflit : git add <fichiers> && git rebase --continue
git push --force-with-lease
```

Toujours `--force-with-lease`, jamais `--force` : le premier refuse d'écraser des commits
qu'on n'a pas vus, le second non.

## Avant tout force-push : vérifier que la branche n'est pas déjà réintégrée

Un force-push sur une branche déjà mergée réintroduit du travail déjà intégré, ou écrase
l'historique de quelqu'un d'autre. **Deux contrôles, dans cet ordre :**

```sh
# 1. La branche est-elle mergée en commits ? (merge classique)
git branch --merged master | grep MA_BRANCHE

# 2. Son CONTENU est-il déjà dans master ? (squash-merge : les commits n'y sont pas, le contenu si)
git diff master MA_BRANCHE --stat          # vide = trees identiques = tout est intégré → ne rien pousser
```

Le second contrôle est le seul fiable après un **squash-merge** : la plateforme écrase les
commits de la branche en un seul, donc `git branch --merged` ne la détecte pas alors que son
travail est bel et bien intégré.

> ⚠️ **Deux points, pas trois.** `git diff master MA_BRANCHE` (ou `master..MA_BRANCHE`) compare
> les **tips** : c'est ce qu'on veut. `git diff master...MA_BRANCHE` (trois points) diffe depuis
> la **merge-base** et reste non-vide même quand la branche est entièrement intégrée — il ne
> répond pas à la question posée.

Si la branche d'intégration a avancé depuis le merge, le diff des tips n'est plus vide (il
montre le travail des autres). Restreindre alors aux fichiers de la branche :

```sh
git diff master MA_BRANCHE -- $(git diff --name-only $(git merge-base master MA_BRANCHE) MA_BRANCHE)
```

Symptôme classique du squash-merge : `git log master..MA_BRANCHE` liste des commits qui
semblent absents de `master`, alors que `git diff master MA_BRANCHE` est vide.

## Reprendre une branche après un squash-merge — `rebase --onto`

Cas concret : `MA_BRANCHE` a été partiellement réintégrée par squash-merge, et on veut
continuer dessus avec **seulement** les commits pas encore intégrés. Un `git rebase master`
rejouerait aussi les commits déjà présents (conflits garantis, doublons). Il faut `--onto` :

```sh
git checkout master && git pull
git log --oneline MA_BRANCHE            # identifier le DERNIER commit déjà intégré (= <base>)
git rebase --onto master <base> MA_BRANCHE
# ne rejoue que les commits POSTÉRIEURS à <base>
git log --oneline master..MA_BRANCHE    # contrôle : il ne doit rester que les commits neufs
git push --force-with-lease
```

`<base>` est le commit jusqu'auquel le travail est déjà intégré — **pas** le point de
divergence. Si après le rebase le diff est vide, il n'y avait rien à reprendre : supprimer la
branche.

## Une fois la branche réintégrée

```sh
git checkout master
git pull
git remote prune origin
git branch -D MA_BRANCHE       # -D et non -d : après un squash-merge, git ignore que c'est mergé
```

## Commits

- **Atomique** : une seule chose, revertable seule.
- **Chemins explicites** au `git add` — jamais `git add -A`, qui embarque ce qu'on n'a pas relu.
- Tout nouveau fichier est versionné dans le même passage que le code qui l'utilise.
- Message court, à l'impératif ou au présent, dans la langue du dépôt. Pas de commits
  conventionnels (`feat:` / `fix:`) sauf si le dépôt les impose déjà.
- **Pousser est une décision humaine** : ne pas pousser sans demande explicite.
