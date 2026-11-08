# Documenso

<img src="logos/documenso.png" width="32" alt=""> Site officiel : [documenso.com](https://documenso.com)

## Ce que c'est

Signature électronique libre (AGPL-3.0) : on dépose un PDF, on place les champs (signature, date, nom), on choisit les signataires et l'ordre de signature ; chacun signe dans son navigateur, sans compte. Le PDF final porte la signature numérique de l'agence et un certificat d'audit (qui a signé, quand, depuis où). C'est l'alternative libre retenue à DocuSign et Yousign, pour les devis de Dolibarr, les contrats et les procès-verbaux de recette.

## Accès

| Depuis | Adresse |
|---|---|
| Machine hôte | `http://localhost:8105` |
| Autres machines, téléphone (Tailscale) | `http://documenso.agence.internal` |

Compte administrateur créé à l'installation : `COURRIEL` de `agence.conf`, mot de passe `ADMIN_PASSWORD` de `~/services/documenso/secrets.env`, rangé dans KeePassXC par `coffre-outils`. Inscriptions fermées sauf `INSCRIPTIONS=oui` dans `agence.conf` (puis `bash install.sh <service>`), et alors ouvertes aux seules adresses `@outils.local` (celles de l'agence et des agents). Les mails (invitations à signer, rappels, document signé) arrivent dans [Mailpit](mailpit.md) : rien ne sort vers Internet. Pour un vrai signataire, copier son lien de signature depuis le document. Service à la demande : en veille au repos, réveillé par la première connexion.

## Installé comment

[`services/documenso/compose.yaml`](../../services/documenso/compose.yaml), d'après le compose de production officiel, lancé par `install.sh` de ce dépôt sauf s'il est écarté de `AGENCE_SERVICES` (`~/.config/agence/agence.conf`) : image `documenso/documenso` et PostgreSQL 15, en versions figées. Le conteneur rejoint le réseau Docker de Mailpit (`mailpit_default`) pour lui envoyer ses mails : **Mailpit doit être démarré avant** (sur une installation neuve, lancer `install.sh mailpit` d'abord). Le certificat de signature est auto-signé, généré à l'installation (`cert.p12`, dix ans) : les lecteurs PDF signalent la signature comme valide mais émise par une autorité non reconnue. Télémétrie coupée (`DOCUMENSO_DISABLE_TELEMETRY`) ; Documenso vérifie encore sa licence auprès de ses serveurs au démarrage. Sous-réseau Docker fixe `10.206.0.0/24`, les plages automatiques étant épuisées sur la machine. Mots de passe, clés de chiffrement et phrase de passe du certificat générés dans `~/services/documenso/secrets.env` (droits 600), jamais dans le dépôt. Port publié sur la machine seulement, puis sur Tailscale par `tailscale serve`.

## Où sont les données

Sous `~/services/documenso/` : `postgres` (la base : comptes, documents et PDF signés, journal d'audit) et `cert.p12` (certificat de signature). Ce dossier est dans la sauvegarde restic. Sans `ENCRYPTION_KEY` et `ENCRYPTION_SECONDARY_KEY` de `secrets.env`, une partie des données de la base est illisible : les sauvegarder ensemble.

## Mettre à jour

Changer la version de l'image dans `services/documenso/compose.yaml` ([versions](https://github.com/documenso/documenso/releases)), vérifier avec `bash install.sh --verifier`, puis `bash install.sh documenso`.

## Le retirer

`sudo docker compose -p documenso -f services/documenso/compose.yaml down`, puis supprimer `~/services/documenso` (les données avec), la ligne de `~/services/homepage/services.yaml` et `tailscale serve --http=8105 off`.

## Liés

- [Dolibarr](dolibarr.md) : les devis à faire signer
- [Mailpit](mailpit.md) : où arrivent ses mails
- Homepage (dépôt installation, `logiciels/auto-heberge/homepage.md`) : la page d'accueil qui le liste
- Tailscale (dépôt installation, `logiciels/reseau-et-synchro/tailscale.md`) : l'accès depuis le téléphone

[Retour à l'agence](../../README.md)
