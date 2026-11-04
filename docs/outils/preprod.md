# preprod

## Ce que c'est

Préprods des sites des clients : une par dépôt client de Forgejo (organisation `<slug>`, dépôt `<slug>`, créés par [client](client.md)), derrière le Caddy du service [preprod](../services/preprod.md). Toutes les minutes, un minuteur systemd utilisateur regarde la branche principale de chaque dépôt client ; si elle a avancé depuis le passage précédent, il reconstruit et relance la préprod.

| Commande | Effet |
|---|---|
| `preprod` | un passage (ce que lance le minuteur) |
| `preprod deployer <slug>` | construit et (re)lance la préprod maintenant |
| `preprod arreter <slug>` | arrête la préprod ; son port interne reste réservé, plus de redéploiement avant le prochain `deployer` |
| `preprod liste` | préprods, adresses, états |
| `preprod --installer`, `--retirer` | minuteur `preprod.timer` (posé par `install.sh preprod`) |

Un dépôt vu pour la première fois n'est pas déployé : sa préprod naît au premier push qui suit, ou par `preprod deployer`.

## Ce qu'elle fait

1. Clone ou met à jour le dépôt dans `~/.cache/agence/preprods/<slug>`, au commit de la branche principale.
2. Construit et lance le service `web` (ou `php`, modèle Symfony) de son `compose.yaml`, projet Docker `preprod-<slug>`, avec une surcharge : image `preprod-<slug>:latest`, port sur `127.0.0.1` seulement (7101, 7102… + 10000), réseau Docker commun `preprod`.
3. Passe au site son adresse (`http://<slug>.preprod.agence.internal`, variables de chaque modèle : `NEXT_PUBLIC_SITE_URL`, `NUXT_PUBLIC_SITE_URL`, `PUBLIC_SITE_URL`, `ORIGIN`… ; `SITE_URL` du modèle Symfony par la surcharge), le DSN de son projet GlitchTip et son site Matomo, environnement `preprod`.
4. Attend que le site réponde, crée au premier déploiement le compte du client (identifiant `<slug>`, mot de passe dans `~/services/preprod/comptes`), écrit son site Caddy à son nom (compte du client et compte `preprod` de l'agence), ajoute la ligne « Recette (préprod) » à `marque-pages/<Client>.tsv`.
5. Pose l'état sur le commit dans Forgejo (contexte « préprod » : en cours, en ligne, échec), met à jour la liste (`http://preprod.agence.internal`) et les sondes de la [surveillance](../services/surveillance.md).
6. Audite la page d'accueil avec Lighthouse : rapport HTML sur `http://preprod.agence.internal/rapports/<slug>.report.html`, scores posés sur le commit (contexte « audit »), puis rapport envoyé à [Lighthouse CI](../services/lhci.md) s'il est installé, pour l'historique commit par commit.

Adresse : `http://<slug>.preprod.agence.internal`, routée par l'aiguilleur du dépôt installation vers le Caddy des préprods (7100), qui choisit la préprod par son nom. Ports internes : 7101, 7102… + 10000, dans l'ordre des premiers déploiements, gardés ensuite. Journal de construction : `~/.local/state/agence/preprods/<slug>.log`. États : `~/.local/state/agence/preprods.json`.

## Limites

- L'API des sites (`API_URL`, `http://localhost:8090` par défaut) n'est joignable que du modèle Symfony, en réseau de la machine : depuis les autres, `localhost` est le conteneur.
- Une préprod tourne en permanence : `preprod arreter` celles qui ne servent plus.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Appels d'API dans `lib/agence_api.py` (Forgejo, GlitchTip, Matomo).

## Liés

- Service : [Préprods (Caddy)](../services/preprod.md)
- Nouveau client : [client](client.md)
- Historique des audits : [Lighthouse CI](../services/lhci.md)

[Retour à l'agence](../../README.md)
