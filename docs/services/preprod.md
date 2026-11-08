# Préprods (Caddy)

<img src="logos/caddy.png" width="32" alt=""> Site officiel : [caddyserver.com](https://caddyserver.com)

## Ce que c'est

Serveur web libre (Apache 2.0), ici en relais devant les préprods des sites des clients : une préprod par dépôt client de Forgejo, chacune à son nom (`<slug>.preprod.agence.internal`), chacune protégée par son propre compte client. Les préprods sont construites et relancées par la commande [`preprod`](../outils/preprod.md), à chaque push sur la branche principale.

## Accès

| Depuis | Adresse |
|---|---|
| La machine qui l'héberge | `http://localhost:7100` (liste des préprods) |
| Les autres appareils (Tailscale) | `http://preprods.agence.internal` (liste), `http://<slug>.preprod.agence.internal` (chaque préprod), par l'aiguilleur du dépôt installation |

La liste a son propre nom, `preprods`, hors du domaine des préprods : sous `preprod.agence.internal`, le gestionnaire de mots de passe proposait le compte `preprod` sur chaque `<slug>.preprod.agence.internal`. L'ancien nom redirige (301, sans mot de passe) vers le nouveau, chemin compris.

La liste montre une carte par préprod : client, adresse, modèle du site (Next.js, Nuxt, SvelteKit, Symfony, Vanilla), dernier déploiement et commit, API et admin s'il y en a, scores du dernier audit Lighthouse, et sa disponibilité lue dans la [surveillance](surveillance.md) (état, disponibilité sur 24 h, 7 et 30 jours, temps de réponse moyen sur 24 h, 30 dernières sondes). Page statique réécrite par `preprod` à chaque passage du minuteur (chaque minute), qui interroge l'API de Gatus en local : la page indique l'heure de sa génération. Style dans [`liste.css`](../../services/preprod/liste.css), intégré à la page : rien n'est chargé d'ailleurs.

Deux sortes de comptes, rangés dans KeePassXC par `coffre-outils` (« Comptes outils ») :

- **un compte par client** : identifiant `<slug>` (`cosidam`…), mot de passe créé au premier déploiement de sa préprod, dans `~/services/preprod/comptes`. C'est celui à donner au client pour sa recette : il n'ouvre que sa préprod, ni celles des autres clients ni la liste ;
- **le compte de l'admin d'une API de client** (préprod `<slug>-api`, voir [preprod](../outils/preprod.md)) : identifiant `COURRIEL`, dans `~/services/preprod/comptes`. L'API elle-même n'a pas de mot de passe Caddy ;
- **le compte de l'agence** : `preprod`, mot de passe `ADMIN_PASSWORD` de `~/services/preprod/secrets.env`. Il ouvre la liste et toutes les préprods ; la surveillance s'en sert pour ses sondes.

## Installé comment

[`services/preprod/compose.yaml`](../../services/preprod/compose.yaml), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` : image `caddy` en version figée, réseau de la machine, ports sur `127.0.0.1` seulement. [`Caddyfile`](../../services/preprod/Caddyfile) importe le mot de passe haché (`~/services/preprod/auth.caddy`, écrit par `preparer.sh`) et un fichier par préprod (`~/services/preprod/sites/<slug>.caddy`, écrit par `preprod`). `apres.sh` installe le minuteur de `preprod`. Permanent : jamais mis en veille.

## Où sont les données

`~/services/preprod` : mot de passe de l'agence, comptes des clients (`comptes`), sites, page de la liste (`accueil/`). Les préprods elles-mêmes se reconstruisent depuis Forgejo : leurs images Docker (`preprod-<slug>:latest`) ne sont pas à sauvegarder.

## Mettre à jour

Changer la version de l'image dans `services/preprod/compose.yaml` et dans `preparer.sh` ([versions](https://github.com/caddyserver/caddy/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh preprod`. Changer le mot de passe : modifier `ADMIN_PASSWORD`, supprimer `~/services/preprod/auth.caddy`, relancer `bash install.sh preprod`.

## Le retirer

`preprod arreter <slug>` pour chaque préprod, `preprod --retirer`, `docker compose -p preprod -f services/preprod/compose.yaml down`, `tailscale serve --http=7100 off`, puis supprimer `~/services/preprod` et `~/.local/state/agence/preprods*`.

## Liés

- [preprod](../outils/preprod.md) : la commande qui construit les préprods
- [Surveillance](surveillance.md) : sonde chaque préprod en ligne
- [Forgejo](forgejo.md) : dépôts des clients, statut « préprod » sur chaque commit

[Retour à l'agence](../../README.md)
