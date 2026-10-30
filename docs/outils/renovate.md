# renovate

## Ce que c'est

Les mises à jour des dépendances (npm, Composer, pip, GitHub Actions, images Docker…) des dépôts GitHub de `RENOVATE_DEPOTS`, proposées en PR sur GitHub chaque lundi matin ; Forgejo les reprend en miroir. Mineures et correctifs sont regroupés en une PR par dépôt, les majeures arrivent à part, et rien n'est fusionné seul : je relis chaque PR. Une version n'est proposée que trois jours après sa sortie, le temps qu'un paquet piégé soit retiré. La configuration vit dans le script : aucune PR d'accueil ni fichier `renovate.json` dans les dépôts. `--essai` liste ce qui serait proposé, sans rien ouvrir.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Renovate tourne dans un conteneur jetable, image officielle `renovate/renovate` à version figée (`IMAGE` en tête du script).

Jeton, à créer une fois sur GitHub (*Settings*, *Developer settings*, *Fine-grained tokens*) : accès aux seuls dépôts de `RENOVATE_DEPOTS`, permissions *Contents*, *Pull requests* et *Workflows* (versions des GitHub Actions) en lecture et écriture, *Issues* en lecture (sans elle, les dépôts privés échouent), expiration d'un an. Puis :

```bash
mkdir -p ~/.config/renovate && (umask 077; cat > ~/.config/renovate/jeton)   # coller le jeton, Entrée, Ctrl+D
renovate --essai        # passage à blanc
renovate --installer    # minuteur du lundi
```

## Où sont les fichiers

Dépôts suivis : `RENOVATE_DEPOTS` de `~/.config/agence/agence.conf` (noms des dépôts du compte `GITHUB_COMPTE`) ; jeton `~/.config/renovate/jeton` (droits 600) ; minuteur `~/.config/systemd/user/renovate.timer` (lundi 7 h, rattrapé au démarrage si la machine était éteinte) ; journal `~/.local/state/agence/renovate.log`.

## Le retirer

`renovate --retirer`, supprimer la commande et son lien dans `~/.local/bin`, le jeton (et le révoquer sur GitHub), puis l'image : `docker rmi renovate/renovate:<version>`.

## Liés

- Écrit dans : GitHub (branches `renovate/*` et PR)
- Tourne avec : bash, jq, Docker

[Retour à l'agence](../../README.md)
