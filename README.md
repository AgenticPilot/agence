# Agence

Une agence fictive complète, où travaillent des agents IA : ses outils auto-hébergés, les commandes qui y relient les agents, ses données de démonstration et l'organisation Paperclip « Agence ». Autonome : il s'installe seul, par `install.sh` ; le dépôt installation, s'il est sur la machine, se contente d'afficher ses outils.

## Organisation

L'organisation Paperclip « Agence » (`services/paperclip/`) : six agents, une chaîne de relecture, et un humain au bout, qui relit, fusionne et valide.

```mermaid
flowchart TD
  K["Humain<br/>relit, fusionne, valide"]
  C["Cadreur · Camille<br/>cadre les tickets"]
  DF["Dev Front · Sacha"]
  DB["Dev Back · Lou"]
  EX["Explorateur · Noam<br/>explore les dépôts"]
  G["Gardien · Dominique<br/>conventions et relecture"]
  CV["Contrôleur Visuel · Charlie<br/>écran contre maquette"]
  K --> C
  C --> DF & DB & EX & G
  G --> CV
```

Chaque agent travaille avec les outils de l'agence, à son nom, par les commandes de `outils/` :

```mermaid
flowchart LR
  A(["Agents"])
  A -- ticket --> T["Teable<br/>tickets"]
  A -- temps --> KI["Kimai<br/>temps"]
  A -- git --> F["Forgejo<br/>dépôts des clients"]
  A -- maquette --> P["Penpot<br/>maquettes"]
  A -- courriel --> M["Mailpit<br/>courriel local"]
  A -- facture --> D["Dolibarr<br/>brouillons de factures"]
  F -. déploiement .-> GT["GlitchTip<br/>erreurs"] & MA["Matomo<br/>audience"]
```

## Installer

`bash install.sh`, autonome : il suffit de Docker, et de Tailscale pour joindre les outils depuis d'autres appareils. Réglages dans `~/.config/agence/agence.conf` (modèle `agence.conf.exemple`, créé au premier lancement avec le nom de la machine sur Tailscale) ; le `machine.conf` du dépôt installation est lu avant s'il existe. Relançable sans risque :

1. services, avec leur compte administrateur (`admin` ou `COURRIEL`, `agence` pour Forgejo), publiés sur Tailscale
2. commandes liées dans `~/.local/bin`
3. règles de l'organisation rendues avec les chemins et le nom de la machine (`services/paperclip/rendre.sh`), mémoire liée
4. comptes des agents et jetons d'API (`jetons`)
5. données fictives (`donnees-fictives`)
6. organisation Paperclip « Agence », si le service `paperclip` fait partie de `AGENCE_SERVICES`

`install.sh` garde l'enchaînement ; ses fonctions sont dans `lib/` : `commun.sh` (messages, secrets, `docker compose`, `service.conf`, comptes) et `paperclip.sh` (règles rendues, import de l'organisation, réglages de l'instance). Les fonctions Paperclip partagées avec le dépôt installation (rendu d'un paquet, import, agents manquants, consignes, routines, `connecter-claude`, script de mémoire `memoire.mjs`) sont dans le dépôt privé `paperclip-commun`, que `install.sh` clone à côté de ce dépôt s'il manque (accès GitHub requis). `install.sh --verifier` valide les `compose.yaml`, `--arreter`, `--demarrer` et `--etat` agissent sur des services installés. Le module `agence` du dépôt installation clone ce dépôt et lance ce même script ; installation ne fait alors qu'afficher les outils (page d'accueil, navigateur « Agence », coffre KeePassXC) en lisant leurs `service.conf`.

Le dépôt est anonyme : les chemins, le nom de la machine et le compte GitHub y sont des gabarits (`{{MAISON}}`, `{{MACHINE}}`, `{{GITHUB}}`), remplacés à l'installation.

## Services

| Service | Rôle | Port | Fiche |
|---|---|---|---|
| [`kimai`](services/kimai/) | temps et factures, comme Harvest | 8010 | [Kimai](docs/services/kimai.md) |
| [`teable`](services/teable/) | tickets et production, comme Podio | 8040 | [Teable](docs/services/teable.md) |
| [`forgejo`](services/forgejo/) | dépôts des clients (forks des modèles), miroirs et modèles GitHub | 3030 | [Forgejo](docs/services/forgejo.md) |
| [`penpot`](services/penpot/) | maquettes, comme Figma | 9001 | [Penpot](docs/services/penpot.md) |
| [`dolibarr`](services/dolibarr/) | comptabilité, devis, factures, FEC | 8020 | [Dolibarr](docs/services/dolibarr.md) |
| [`mattermost`](services/mattermost/) | messagerie, comme Slack | 8065 | [Mattermost](docs/services/mattermost.md) |
| [`glitchtip`](services/glitchtip/) | erreurs des applications, compatible Sentry | 8000 | [GlitchTip](docs/services/glitchtip.md) |
| [`mailpit`](services/mailpit/) | boîte mail locale des agents, rien ne sort | 8025 | [Mailpit](docs/services/mailpit.md) |
| [`code-server`](services/code-server/) | VS Code dans le navigateur | 8070 | [code-server](docs/services/code-server.md) |
| [`storybook`](services/storybook/) | composants de boilerplates-ui, la bibliothèque commune des sites | 6006 | [Storybook](docs/services/storybook.md) |
| [`matomo`](services/matomo/) | mesure d'audience des sites des clients, comme Google Analytics | 8030 | [Matomo](docs/services/matomo.md) |

Chaque service : `compose.yaml`, `service.conf` (port, carte de la page d'accueil, groupe, sous-groupe et rang, identifiant du compte, lu par `install.sh`, et par la page d'accueil, le navigateur « Agence » et `coffre-outils` du dépôt installation), `preparer.sh` (dossiers et secrets), au besoin `compte.sh` (compte et réglages de premier démarrage) et `apres.sh` (après chaque démarrage).

## Commandes

| Commande | Rôle | Fiche |
|---|---|---|
| `temps` | chronomètres Kimai | [temps](docs/outils/temps.md) |
| `ticket` | tickets Teable, liés aux PR, maquettes et temps | [ticket](docs/outils/ticket.md) |
| `maquette` | maquettes fil de fer Penpot d'un ticket | [maquette](docs/outils/maquette.md) |
| `facture` | brouillons de factures Dolibarr depuis Kimai | [facture](docs/outils/facture.md) |
| `courriel` | boîtes mail locales des agents, dans Mailpit | [courriel](docs/outils/courriel.md) |
| `jetons` | comptes des agents et jetons d'API, créés d'office | [jetons](docs/outils/jetons.md) |
| `donnees-fictives` | données de démonstration recréées depuis `donnees/` | [donnees-fictives](docs/outils/donnees-fictives.md) |
| `client` | nouveau client créé dans tous les outils, d'un coup | [client](docs/outils/client.md) |
| `connecter-claude` | abonnement Claude de Paperclip, avec un jeton d'un an | [connecter-claude](docs/outils/connecter-claude.md) |

Aucun secret dans ce dépôt : mots de passe dans `~/services/<service>/secrets.env`, jetons dans `~/.config/<outil>/jeton` et `~/.config/agents/<agent>/`. Toutes les données sont FICTIVES.

## Autres dossiers

- `donnees/` : jeu de données fictives, un dossier par application (`kimai/`, `teable/`, `forgejo/` avec les dépôts en paquets git, `penpot/`, `dolibarr/`)
- `services/paperclip/` : le Paperclip de l'agence et son organisation « Agence » (agents, projets, `regles/`, `memoire/`), importée par le module `paperclip` d'installation
