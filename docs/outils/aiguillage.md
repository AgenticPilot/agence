# aiguillage

## Ce que c'est

D'un ticket Teable à une tâche Paperclip, sans modèle : quand j'assigne un ticket « À faire » à un agent, il clone le dépôt du client, régénère sa carte, crée la tâche dans le projet du client, l'assigne à l'agent et écrit son adresse dans le champ « Tâche Paperclip ». Il recopie ensuite chaque changement d'état de la tâche en commentaire du ticket, sans jamais toucher au statut. Le contenu du ticket est passé comme une donnée encadrée, pas comme une instruction. Il fait vivre le ticket comme interface unique : un ticket sans statut (formulaire « Nouvelle demande ») passe en « À faire », le ticket aiguillé passe en « Cadrage », la fiche de cadrage est recopiée dans le champ interne « Cadrage » à chaque révision, et les réponses du client (statut « Retour agence ») sont transmises à la tâche, ce qui réveille l'agent. Il relève aussi les temps des agents (une ligne par session au champ interne « Journal ») ([temps-agents](temps-agents.md)) et, quand je passe un ticket en « Validé client » ou « Fait », fait son brouillon de facture : depuis le devis au forfait (`facture devis N`), depuis ses temps au réel (`facture brouillon --ticket N`) ; l'adresse va dans le champ « Facture » du ticket. Un ticket interne (client Agence) n'est pas facturé : il reçoit au Journal une ligne de clôture avec la valeur de ses runs. Une fois la facture faite (ou la ligne de clôture écrite), le ticket passe « Fait » et sa tâche Paperclip « done », ce qui lève les dépendances des tâches qui l'attendaient. Je réponds aux questions des agents dans Paperclip (cartes de questions) : l'aiguillage recopie mes réponses dans le champ « Réponses » du ticket, pour la trace et la vue du client. Le statut du ticket suit la tâche tant qu'il en est au travail de l'agence : reprise après réponse → « Cadrage » (Cadreur) ou « En cours » ; carte de questions en attente → « Retour client » (une demande de confirmation de clôture relève de la relecture) (bloquée sur une dépendance : reste « En cours ») ; rendue sans question ouverte → « En relecture ». « Devis à valider », « Validé client » et « Fait » ne sont jamais changés par ce suivi. La vue Teable « À traiter » liste les tickets qui m'attendent ; je valide dans Teable (« Validé client »). **Devis validé** : quand je valide (ou signe) dans Dolibarr le devis d'un ticket en « Devis à valider », le ticket passe « En cours », les questions restées sans réponse sont tenues pour tranchées par les recommandations du Cadreur, et l'agent qui tient la tâche est prévenu d'exécuter le plan ; un devis refusé le renvoie en « Retour client ». Un ticket chaîné qui a déjà sa tâche, bloquée en attendant le précédent, est repris (un commentaire réveille l'agent) quand le précédent est validé. **Blocages signalés** : une tâche bloquée, ou qui n'avance plus (aucun run en cours, rien depuis 10 minutes), est signalée une fois en commentaire du ticket par ntfy (ntfy de la machine, sujet `NTFY_SUJET` de `machine.conf`, à défaut `NTFY_URL` de `~/.config/ntfy/env` ; la notification ouvre la tâche) et dans le canal Mattermost « alertes » (mention @admin, posté par le compte de l'intendant), avec le début du dernier commentaire de la tâche. **Fil trop long** : une tâche de plus de 20 commentaires ou 80 Ko ne peut plus être relue par les agents (`spawn E2BIG`) ; l'aiguillage crée une tâche de suite (même projet, même agent, consigne d'origine, lien vers l'ancienne, dernier commentaire), y relie le ticket et annule l'ancienne, avec « Suite : AGE-n » en tête de sa description, quand aucun run ne la tient ; les tâches qui dépendaient de l'ancienne dépendent alors de la suite (pour Paperclip, une dépendance annulée reste non résolue). **Chaînage** : un ticket dont le champ interne « Après le ticket » vaut N n'est lancé qu'une fois le ticket N en « Validé client » ou « Fait » ; sa tâche Paperclip renvoie à celle du ticket N, pour que l'agent parte de son résultat. `--essai` dit ce qui serait fait.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin`.

## Où sont les fichiers

Minuteur `~/.config/systemd/user/aiguillage.timer` (toutes les minutes, posé par `aiguillage --installer`, retiré par `--retirer`) ; journal `~/.local/state/agence/aiguillage.log` ; clones `~/.cache/agence/depots/`.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin` (et `aiguillage --retirer` avant).

## Liés

- Écrit dans : Teable (lien et commentaires), Paperclip (tâches)
- Tourne avec : bash, curl, jq, git

[Retour à l'agence](../../README.md)
