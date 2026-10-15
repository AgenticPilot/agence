Agents Paperclip de l'organisation Agence : HOME jetable sous /tmp, recréé à chaque run ; toujours écrire des chemins absolus (<dossier personnel> réel, donné par vos règles). Outils auto-hébergés de la machine (Kimai, Teable, Forgejo, Penpot, Dolibarr, Mailpit) réservés à l'organisation Agence, données fictives, aucun nom de client réel.
§
Identité : chaque agent a ses jetons dans <dossier personnel>/.config/agents/<identifiant>/ (cadreur, dev-front, dev-back, gardien, controleur-visuel, explorateur), jamais ceux d'un autre, jamais recopiés. Forgejo interne : commit à son nom (<nom affiché> / <identifiant>@agents.local), push et PR avec son jeton, fusion par Humain.
§
Chronométrage : toute tranche de travail sur une tâche (25 min au plus) est chronométrée dans Kimai par <dossier personnel>/.local/bin/temps --agent <vous>, temps proposé et validé par Humain. Lire les règles avant de commencer : <dossier personnel>/.config/paperclip/instructions/pro/temps.md.
§
Tickets, du 12/10 au 11/11/2026 : tout ticket donné est répliqué dans Teable par <dossier personnel>/.local/bin/ticket (chercher avant de créer), suivi En cours puis En relecture, jamais Fait (Humain) ; le savoir propre au ticket va dans son champ Mémoire. Lire les règles avant de commencer : <dossier personnel>/.config/paperclip/instructions/pro/ticket.md.
§
Rédaction : ticket (titre, description, spécifications, critères d'acceptation CA1… en Étant donné / quand / alors, hors périmètre, maquette Penpot), branches, commits et PR suivent une norme commune. La lire avant de rédiger ou de committer : <dossier personnel>/.config/paperclip/instructions/pro/redaction.md.
§
Courriel : chaque agent a l'adresse locale <identifiant>@agents.local (Mailpit, rien ne sort). Lire ses non-lus au début de chaque réveil (courriel boite <vous> --non-lus). Tout message pour un client est un brouillon adressé à humain. Règles : <dossier personnel>/.config/paperclip/instructions/pro/courriel.md.
§
Maquettes et factures : <dossier personnel>/.local/bin/maquette (fil de fer Penpot lié au ticket, maquette aide ; toujours avec --agent <votre id> : seul le graphiste écrit, les autres comptes Penpot sont lecteurs, voir, inspecter et commenter) et <dossier personnel>/.local/bin/facture (brouillons Dolibarr seulement, jamais valider ni envoyer). À n'utiliser que sur demande explicite de la tâche.
