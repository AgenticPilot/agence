# Agence

Une agence fictive complète, où travaillent des agents IA : ses outils auto-hébergés, les commandes qui y relient les agents, ses données de démonstration et l'organisation Paperclip « Agence ». Autonome : il s'installe seul, par `install.sh` ; le dépôt installation, s'il est sur la machine, se contente d'afficher ses outils.

## Organisation

L'organisation Paperclip « Agence » (`services/paperclip/`) : neuf agents, une chaîne de relecture, et un humain au bout, qui relit, fusionne et valide. Un ticket Teable assigné à un agent devient une tâche Paperclip (`aiguillage`) ; le Cadreur lit le code et la documentation une fois et transmet un plan d'exécution ; les agents tranchent avec les référentiels officiels (`referentiel`) ; ce qui est mécanique passe par des scripts.

```mermaid
flowchart TD
  K["Humain<br/>relit, fusionne, valide"]
  C["Cadreur · Camille<br/>cadre les tickets"]
  DF["Dev Front · Sacha"]
  DB["Dev Back · Lou"]
  EX["Explorateur · Noam<br/>explore les dépôts"]
  G["Gardien · Dominique<br/>conventions et relecture"]
  CV["Contrôleur Visuel · Charlie<br/>écran contre maquette"]
  DA["Directeur Artistique · Sacha<br/>identité et signature"]
  GR["Graphiste · Alix<br/>maquettes Penpot"]
  IN["Intendant · Morgan<br/>coûts et rentabilité"]
  K --> C
  C --> DF & DB & EX & G & DA & IN
  G --> CV
  DA --> GR
  CV -. écart à arbitrer .-> DA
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

1. services, avec leur compte administrateur (`admin` ou `COURRIEL`, `agence` pour Forgejo), inscriptions publiques fermées (`INSCRIPTIONS=oui` dans `agence.conf` les ouvre), mails envoyés au [Mailpit](docs/services/mailpit.md) de l'agence (Mailpit démarré en premier), publiés sur Tailscale : sur leur port (`http://<machine>:<port>`), ou en `http://<service>.agence.internal` sans port quand l'aiguilleur du dépôt installation tourne sur la machine
2. commandes liées dans `~/.local/bin`
3. règles de l'organisation rendues avec les chemins et le nom de la machine (`services/paperclip/rendre.sh`), mémoire liée
4. comptes des agents et jetons d'API (`jetons`)
5. données fictives (`donnees-fictives`)
6. organisation Paperclip « Agence », si le service `paperclip` fait partie de `AGENCE_SERVICES` : agents, consignes, skills propres à chaque agent, réglages (modèle, plafond de tours), routines en pause ; puis le minuteur de l'aiguillage (tickets vers Paperclip, relevé des temps des agents)

`install.sh` garde l'enchaînement ; ses fonctions sont dans `lib/` : `commun.sh` (messages, secrets, `docker compose`, `service.conf`, comptes), `demande.sh` (services à la demande) et `paperclip.sh` (règles rendues, import de l'organisation, réglages de l'instance). Les fonctions Paperclip partagées avec le dépôt installation (rendu d'un paquet, import, agents manquants, consignes, routines, `connecter-claude`, script de mémoire `memoire.mjs`) sont dans le dépôt privé `paperclip-commun`, que `install.sh` clone à côté de ce dépôt s'il manque (accès GitHub requis). `install.sh --verifier` valide les `compose.yaml`, `--arreter`, `--demarrer` et `--etat` agissent sur des services installés. Le module `agence` du dépôt installation clone ce dépôt et lance ce même script ; installation ne fait alors qu'afficher les outils (page d'accueil, navigateur « Agence », coffre KeePassXC) en lisant leurs `service.conf`.

Le dépôt est anonyme : les chemins, le nom de la machine et le compte GitHub y sont des gabarits (`{{MAISON}}`, `{{MACHINE}}`, `{{GITHUB}}`), remplacés à l'installation.

## Services

| Service | Rôle | Port | Fiche |
|---|---|---|---|
| [`kimai`](services/kimai/) | temps des agents et d'Humain, base de la facturation | 8010 | [Kimai](docs/services/kimai.md) |
| [`teable`](services/teable/) | tickets de production, source de l'aiguillage | 8040 | [Teable](docs/services/teable.md) |
| [`forgejo`](services/forgejo/) | dépôts des clients (forks des modèles), miroirs et modèles GitHub | 3030 | [Forgejo](docs/services/forgejo.md) |
| [`penpot`](services/penpot/) | maquettes, comme Figma | 9001 | [Penpot](docs/services/penpot.md) |
| [`dolibarr`](services/dolibarr/) | comptabilité, devis, factures, FEC | 8020 | [Dolibarr](docs/services/dolibarr.md) |
| [`mattermost`](services/mattermost/) | messagerie, comme Slack | 8065 | [Mattermost](docs/services/mattermost.md) |
| [`glitchtip`](services/glitchtip/) | erreurs des applications, compatible Sentry | 8000 | [GlitchTip](docs/services/glitchtip.md) |
| [`mailpit`](services/mailpit/) | boîte mail locale des agents, rien ne sort | 8025 | [Mailpit](docs/services/mailpit.md) |
| [`code-server`](services/code-server/) | VS Code dans le navigateur | 8070 | [code-server](docs/services/code-server.md) |
| [`storybook`](services/storybook/) | composants de boilerplates-ui, la bibliothèque commune des sites | 6016 | [Storybook](docs/services/storybook.md) |
| [`matomo`](services/matomo/) | mesure d'audience des sites des clients, comme Google Analytics | 8030 | [Matomo](docs/services/matomo.md) |
| [`n8n`](services/n8n/) | flux automatisés entre les outils, comme Zapier | 5678 | [n8n](docs/services/n8n.md) |
| [`onyx`](services/onyx/) | assistant branché sur les sources de l'agence, recherche RAG | 8050 | [Onyx](docs/services/onyx.md) |
| [`laya`](services/laya/) | décisions typées sur un texte (tri, routage), API seule | 8060 | [Laya](docs/services/laya.md) |
| [`ia-locale`](services/ia-locale/) | discussion avec les modèles locaux (Ollama, LM Studio) | 8093 | [Open WebUI](docs/services/open-webui.md) |
| [`preprod`](services/preprod/) | préprods des sites des clients, avec mot de passe | 7100 | [Préprods](docs/services/preprod.md) |
| [`surveillance`](services/surveillance/) | disponibilité des outils et des préprods, alertes ntfy et Mattermost | 8075 | [Surveillance](docs/services/surveillance.md) |
| [`lhci`](services/lhci/) | historique des audits Lighthouse des préprods, commit par commit | 8085 | [Lighthouse CI](docs/services/lhci.md) |
| [`docmost`](services/docmost/) | wiki et documentation de l'agence, comme Confluence | 8115 | [Docmost](docs/services/docmost.md) |
| [`tolgee`](services/tolgee/) | traduction des sites des clients, comme Lokalise | 8100 | [Tolgee](docs/services/tolgee.md) |
| [`documenso`](services/documenso/) | signature électronique des devis et contrats, comme DocuSign | 8105 | [Documenso](docs/services/documenso.md) |
| [`formbricks`](services/formbricks/) | formulaires et enquêtes, comme Typeform | 8110 | [Formbricks](docs/services/formbricks.md) |

**À la demande** : un service dont le `service.conf` porte `DEMANDE=oui` est en veille au repos et se réveille à la première connexion, d'un navigateur comme d'un agent (la première attend son démarrage, jusqu'à une ou deux minutes pour Onyx). systemd utilisateur écoute son port (`agence-<service>.socket`), démarre ses conteneurs, qui écoutent sur le port + 10000, et relaie le trafic ; sans connexion pendant 15 minutes (`DEMANDE_INACTIVITE` de `agence.conf`), il les arrête ([`lib/demande.sh`](lib/demande.sh)). Restent permanents : Forgejo, Mailpit, n8n, Paperclip, Teable (minuteurs et tâches planifiées), Caddy des préprods et la surveillance. `install.sh --etat` dit « en veille ». Les préprods des clients suivent le même principe, avec leurs propres unités (`preprod-<slug>.socket`), posées par [`preprod`](docs/outils/preprod.md) : réveillées à leur première visite, API et base comprises, rendormies après la même inactivité et après chaque déploiement.

Chaque service : `compose.yaml`, `service.conf` (port, carte de la page d'accueil, groupe, sous-groupe et rang, identifiant du compte, lu par `install.sh`, et par la page d'accueil, le navigateur « Agence » et `coffre-outils` du dépôt installation), `preparer.sh` (dossiers et secrets), au besoin `compte.sh` (compte et réglages de premier démarrage) et `apres.sh` (après chaque démarrage).

## Commandes

| Commande | Rôle | Fiche |
|---|---|---|
| `temps` | chronomètres Kimai | [temps](docs/outils/temps.md) |
| `ticket` | tickets Teable, liés aux PR, maquettes et temps | [ticket](docs/outils/ticket.md) |
| `maquette` | maquettes Penpot d'un ticket, habillées à l'identité du client | [maquette](docs/outils/maquette.md) |
| `referentiel` | une section d'un texte officiel (RGAA, WCAG, ASVS, RGESN, PSR…) | [referentiel](docs/outils/referentiel.md) |
| `carte-depot` | carte compacte d'un dépôt, à lire avant d'explorer | [carte-depot](docs/outils/carte-depot.md) |
| `audit-auto` | contrôles d'un dépôt, rapport réduit aux échecs | [audit-auto](docs/outils/audit-auto.md) |
| `capture-ecarts` | captures par largeur et écarts avec la maquette | [capture-ecarts](docs/outils/capture-ecarts.md) |
| `contraste` | contraste des couleurs d'une fiche d'identité (WCAG) | [contraste](docs/outils/contraste.md) |
| `aiguillage` | ticket Teable assigné → tâche Paperclip, toutes les minutes | [aiguillage](docs/outils/aiguillage.md) |
| `devis` | brouillon de devis Dolibarr depuis la fiche de cadrage, au forfait ou au réel | [devis](docs/outils/devis.md) |
| `temps-agents` | chaque run d'agent devient un temps Kimai exact, au prix coût API + marge | [temps-agents](docs/outils/temps-agents.md) |
| `calibrage` | facteurs de correction des estimations, d'après le réel | [calibrage](docs/outils/calibrage.md) |
| `bilan-agence` | coûts, facturation et écarts d'estimation de la semaine | [bilan-agence](docs/outils/bilan-agence.md) |
| `contexte-agents` | octets injectés à chaque run, par agent | [contexte-agents](docs/outils/contexte-agents.md) |
| `recette-cadrage` | tickets du chantier de l'agence, pour éprouver le cadrage | [recette-cadrage](docs/outils/recette-cadrage.md) |
| `vues-clients` | une vue partagée Teable par client, sans les champs internes, avec mot de passe | [vues-clients](docs/outils/vues-clients.md) |
| `chantier-agence` | chantier interne non facturable : identité et site de l'agence | [chantier-agence](docs/outils/chantier-agence.md) |
| `facture` | brouillons de factures Dolibarr depuis Kimai, au taux de chaque temps | [facture](docs/outils/facture.md) |
| `courriel` | boîtes mail locales des agents, dans Mailpit | [courriel](docs/outils/courriel.md) |
| `jetons` | comptes des agents et jetons d'API, créés d'office | [jetons](docs/outils/jetons.md) |
| `donnees-fictives` | données de démonstration recréées depuis `donnees/` | [donnees-fictives](docs/outils/donnees-fictives.md) |
| `client` | nouveau client créé dans tous les outils, d'un coup | [client](docs/outils/client.md) |
| `preprod` | préprod de chaque dépôt client, reconstruite à chaque push | [preprod](docs/outils/preprod.md) |
| `connecter-claude` | abonnement Claude de Paperclip, avec un jeton d'un an | [connecter-claude](docs/outils/connecter-claude.md) |
| `modele-agents` | agents sur le modèle local ou sur l'abonnement Claude, en une commande | [modele-agents](docs/outils/modele-agents.md) |
| `renovate` | mises à jour des dépendances des dépôts GitHub, en PR chaque lundi | [renovate](docs/outils/renovate.md) |

Aucun secret dans ce dépôt : mots de passe dans `~/services/<service>/secrets.env`, jetons dans `~/.config/<outil>/jeton` et `~/.config/agents/<agent>/`. Toutes les données sont FICTIVES.

## Autres dossiers

- `donnees/` : jeu de données fictives, un dossier par application (`kimai/`, `teable/`, `forgejo/` avec les dépôts en paquets git, `penpot/`, `dolibarr/`)
- `services/paperclip/` : le Paperclip de l'agence et son organisation « Agence » (agents, projets, `regles/`, `memoire/`), importée par le module `paperclip` d'installation
