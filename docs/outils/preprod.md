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

**API et admin d'un client** : si l'organisation du client a aussi un dépôt `api`, créé depuis le modèle `agence/boilerplate-api-platform` (Forgejo, « Utiliser ce modèle »), sa préprod `<slug>-api` est déployée avec le site, puis à chaque push sur sa branche principale :

- adresse `http://<slug>-api.preprod.agence.internal`, admin EasyAdmin sur `/admin` ([ADR 0001 du modèle](https://github.com/kewinMarchand/boilerplate-api-platform/blob/main/doc/adr/0001-administration-easyadmin-dans-l-api.md)) ;
- image de production et base PostgreSQL du `compose.yaml` du dépôt, dont le volume est gardé d'un déploiement à l'autre ; migrations Doctrine à chaque déploiement ;
- au premier déploiement seulement : données de démonstration (fixtures, chargées par l'image de développement), puis compte de l'admin (`COURRIEL`, mot de passe dans `~/services/preprod/comptes`, libellé « Admin <Client> ») ;
- pas de mot de passe Caddy : le navigateur appelle l'API depuis le site, et `/admin` a sa propre connexion. CORS limité à l'adresse du site ;
- mails (Symfony Mailer : messages de contact du modèle) vers le [Mailpit](../services/mailpit.md) de l'agence : `MAILER_DSN=smtp://mailpit-app-1:1025`, `MAILER_FROM=no-reply@<slug>.preprod.agence.internal`, sans effet sur une API qui n'envoie pas de mail ; le Mailpit du `compose.yaml` du dépôt, s'il en a un, démarre sans port publié ;
- le site reçoit `API_URL` : l'adresse publique au build (navigateur), l'adresse du conteneur de l'API à l'exécution (serveur du site) ; le modèle Nuxt, qui ne lit que les variables `NUXT_*`, la reçoit aussi en `NUXT_API_URL`.
- le site est alors construit par `docker build --network host` : le réseau des builds de Docker ne résout pas les noms Tailscale, et les pages statiques (menu des catégories, plan du site, sitemap) seraient générées sans l'API. `docker compose` demande pour cela un droit (`network.host`) qu'il ne sait pas accorder.

## Ce qu'elle fait

1. Clone ou met à jour le dépôt dans `~/.cache/agence/preprods/<slug>`, au commit de la branche principale.
2. Suspend la veille de la préprod (et réveille son API), puis construit et lance le service `web` (ou `php`, modèle Symfony) de son `compose.yaml`, projet Docker `preprod-<slug>`, avec une surcharge : image `preprod-<slug>:latest`, port interne sur `127.0.0.1` seulement (7101, 7102… + 10000), réseau Docker commun `preprod`.
3. Passe au site son adresse (`http://<slug>.preprod.agence.internal`, variables de chaque modèle : `NEXT_PUBLIC_SITE_URL`, `NUXT_PUBLIC_SITE_URL`, `PUBLIC_SITE_URL`, `ORIGIN`… ; `SITE_URL` du modèle Symfony par la surcharge), le DSN de son projet GlitchTip et son site Matomo, environnement `preprod`.
4. Attend que le site réponde, crée au premier déploiement le compte du client (identifiant `<slug>`, mot de passe dans `~/services/preprod/comptes`), écrit son site Caddy à son nom (compte du client et compte `preprod` de l'agence), relayé vers le port public (7101…), ajoute la ligne « Recette (préprod) » à `marque-pages/<Client>.tsv`.
5. Pose l'état sur le commit dans Forgejo (contexte « préprod » : en cours, en ligne, échec), met à jour la liste (`http://preprods.agence.internal`, avec l'état de chaque préprod, en veille ou démarrée, réécrite aussi à chaque passage).
6. Audite la page d'accueil avec Lighthouse, en trois passages dont il garde le médian (score de performance), pour ne pas noter une préprod sur un passage lancé pendant d'autres déploiements : rapport HTML sur `http://preprods.agence.internal/rapports/<slug>.report.html`, scores posés sur le commit (contexte « audit »), puis rapport envoyé à [Lighthouse CI](../services/lhci.md) s'il est installé, pour l'historique commit par commit.
7. Remet la préprod en veille, conteneurs arrêtés, même en cas d'échec.

## En veille au repos

Comme les services à la demande ([`lib/demande.sh`](../../lib/demande.sh)) : une préprod ne consomme rien tant que personne ne l'ouvre.

- `preprod-<slug>.socket` : systemd utilisateur écoute le port public (7101…), vers lequel Caddy relaie. Au démarrage du socket (boot, mise en veille), il arrête les conteneurs du projet, que `restart: unless-stopped` relancerait au boot.
- `preprod-<slug>-conteneurs.service` : à la première connexion, démarre tous les conteneurs du projet (`docker compose -p preprod-<slug> start`, base comprise pour une API), puis attend que la préprod réponde ; la première requête attend ce démarrage au lieu d'échouer.
- `preprod-<slug>.service` : relaie vers le port interne (`systemd-socket-proxyd`) ; sans connexion pendant `DEMANDE_INACTIVITE` (`agence.conf`, 15 minutes par défaut), il s'arrête, puis les conteneurs (`StopWhenUnneeded`).
- Le serveur d'un site joint son API par le conteneur de l'API, sans passer par Caddy : les conteneurs du site réclament ceux de l'API (`Wants=`), démarrés avant eux et arrêtés après eux. Le navigateur, lui, réveille l'API par son adresse publique.
- La surveillance ne sonde pas les préprods : la sonde les réveillerait sans cesse. Le Caddy des préprods reste sondé.
- `preprod liste` et la liste des préprods disent « en veille » ou « démarrée » ; `preprod arreter` retire les unités.
- Une préprod d'avant la veille reçoit ses unités au passage suivant du minuteur.

Adresse : `http://<slug>.preprod.agence.internal`, routée par l'aiguilleur du dépôt installation vers le Caddy des préprods (7100), qui choisit la préprod par son nom. Ports internes : 7101, 7102… + 10000, dans l'ordre des premiers déploiements, gardés ensuite. Journal de construction : `~/.local/state/agence/preprods/<slug>.log`. États : `~/.local/state/agence/preprods.json`.

## Limites

- L'API des sites (`API_URL`, `http://localhost:8090` par défaut) n'est joignable que du modèle Symfony, en réseau de la machine : depuis les autres, `localhost` est le conteneur.
- Une préprod en veille garde ses images et ses volumes : `preprod arreter` celles qui ne servent plus (`preprod arreter <slug>-api` pour une API).
- La première visite attend le démarrage de la préprod (et de son API).
- La base de l'API d'un client n'est pas sauvegardée : c'est un volume Docker (`preprod-<slug>-api_database_data`), des données de démonstration.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`. Appels d'API dans `lib/agence_api.py` (Forgejo, GlitchTip, Matomo).

## Liés

- Service : [Préprods (Caddy)](../services/preprod.md)
- Nouveau client : [client](client.md)
- Historique des audits : [Lighthouse CI](../services/lhci.md)

[Retour à l'agence](../../README.md)
