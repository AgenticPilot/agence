# Surveillance (Gatus)

<img src="logos/gatus.png" width="32" alt=""> Site officiel : [gatus.io](https://gatus.io)

## Ce que c'est

Page d'état et sondes, libre (Apache 2.0) : Gatus interroge régulièrement chaque adresse, garde l'historique et alerte quand une adresse ne répond plus, puis quand elle est rétablie. Ici : les outils permanents de l'agence (Forgejo, Mailpit, n8n, Paperclip, Teable, Caddy des préprods), chaque minute, et les préprods en ligne, toutes les 2 minutes (code 200 en moins de 5 s). Alerte après 3 échecs de suite.

Les services à la demande (`DEMANDE=oui`) ne sont pas sondés : la sonde les réveillerait sans cesse.

## Accès

| Depuis | Adresse |
|---|---|
| La machine qui l'héberge | `http://localhost:8075` |
| Les autres appareils (Tailscale) | `http://surveillance.agence.internal` |

Page en lecture, sans compte. Alertes : ntfy de la machine (sujet `NTFY_SUJET` de `machine.conf`) et canal Mattermost « alertes » de l'équipe agence, posté par l'intendant avec la mention @admin, si le canal existe (l'aiguillage le crée à sa première alerte).

## Installé comment

[`services/surveillance/compose.yaml`](../../services/surveillance/compose.yaml), lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` : image `twinproduction/gatus` en version figée, réseau de la machine, écoute sur `127.0.0.1`. Configuration générée dans `~/services/surveillance/config`, un fichier par source, que Gatus fusionne et relit à chaque changement :

- `base.yaml` (stockage, alertes) et `outils.yaml` (outils permanents installés) : `preparer.sh`, à chaque `install.sh surveillance`
- `preprods.yaml` : la commande [`preprod`](../outils/preprod.md), à chaque déploiement ou arrêt

## Où sont les données

`~/services/surveillance/data/data.db` (historique des sondes), et le jeton Mattermost de l'intendant dans `secrets.env`.

## Mettre à jour

Changer la version de l'image dans `services/surveillance/compose.yaml` ([versions](https://github.com/TwiN/gatus/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh surveillance`.

## Le retirer

`docker compose -p surveillance -f services/surveillance/compose.yaml down`, `tailscale serve --http=8075 off`, puis supprimer `~/services/surveillance`.

## Liés

- [Préprods](preprod.md) : les sites sondés ; leur liste (`http://preprods.agence.internal`) affiche la disponibilité lue dans l'API de Gatus
- [Mattermost](mattermost.md) : canal « alertes »
- ntfy (dépôt installation) : notifications sur le téléphone

[Retour à l'agence](../../README.md)
