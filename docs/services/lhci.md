# Lighthouse CI

<img src="logos/lhci.png" width="32" alt=""> Site officiel : [github.com/GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)

## Ce que c'est

Serveur libre (Apache 2.0) de Google qui garde l'historique des audits Lighthouse : performance, accessibilité, bonnes pratiques et SEO, commit par commit, avec la comparaison d'un build à celui du commit précédent. Ici, un projet par client : chaque mise en ligne d'une préprod y envoie son audit. Il complète `audit-auto`, qui audite un dépôt au moment d'une relecture, sans rien garder.

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8085` |
| Autres machines, téléphone (Tailscale) | `http://lhci.agence.internal` |

Compte : `agence`, mot de passe `ADMIN_PASSWORD` de `~/services/lhci/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Il protège l'interface et l'API.

## Comment les audits arrivent

[`outils/preprod`](../outils/preprod.md) lance Lighthouse à chaque mise en ligne d'une préprod, puis envoie le rapport ici (fonction `historique`) : projet créé au premier envoi, au nom du dépôt, jeton rangé dans `~/services/lhci/projets.json` (droits 600) ; build rattaché au commit déployé, à sa branche, à son message, avec le commit parent pour la comparaison. Un envoi qui échoue est noté au journal de la préprod, sans bloquer le déploiement. Le service est en veille au repos : le premier envoi le réveille.

Lighthouse 13 (celui de `preprod`) et le serveur 0.15 (construit pour Lighthouse 12) sont compatibles : rapports acceptés, scores calculés et affichés, vérifié le 30/10/2026.

## Installé comment

[`services/lhci/compose.yaml`](../../services/lhci/compose.yaml), d'après la documentation officielle du serveur, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `patrickhulce/lhci-server` en version figée, base SQLite, authentification basique. Mot de passe généré à l'installation dans `~/services/lhci/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/lhci/` : `data/lhci.db` (la base, avec tous les rapports) et `projets.json` (jetons des projets). Ce dossier est dans la sauvegarde restic.

## Mettre à jour

Changer la version de l'image dans `services/lhci/compose.yaml` ([versions](https://github.com/GoogleChrome/lighthouse-ci/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh lhci`.

## Le retirer

`sudo docker compose -p lhci -f services/lhci/compose.yaml down`, puis supprimer `~/services/lhci` (l'historique avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8085 off`. Sans `~/services/lhci/secrets.env`, `preprod` cesse d'envoyer ses audits.

## Liés

- [preprod](../outils/preprod.md) : lance l'audit de chaque préprod et l'envoie ici
- [Préprods](preprod.md) : le dernier rapport de chaque préprod, en HTML
- [Surveillance](surveillance.md) : la disponibilité des préprods, pas leur qualité
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste

[Retour à l'agence](../../README.md)
