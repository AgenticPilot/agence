---
name: nouveau-client
description: Réagir à une demande de nouveau client de l'agence — recueillir auprès d'Humain le nom, le modèle front et l'adresse du site, lui préparer la commande `client nouveau` qu'il lance sur la machine, puis vérifier la sortie et compléter côté Paperclip (étiquette, tâches rattachées). À charger quand une tâche ou un message annonce un nouveau client, ou qu'un ticket cite un client absent des outils.
---

# Nouveau client

## Quand

- Une tâche ou un message d'Humain annonce un nouveau client.
- Un ticket cite un client inconnu : `ticket` refuse sa valeur « Client », ou aucun projet Paperclip ne porte son nom.

## Ce que vous ne faites pas

- **Vous ne lancez pas la commande.** Elle utilise les jetons d'administration des outils, que vous n'avez pas. Humain la lance sur la machine.
- **Rien vers l'extérieur** : ni devis, ni facture, ni courriel au client. Tout ce qui part vers un tiers est validé par Humain.
- Pas de canal Mattermost : l'agence n'en crée pas par client.

## 1. Recueillir

Une seule question à Humain (interaction `ask_user_questions`, tâche en revue), avec ce qui manque et seulement ce qui manque :

- le **nom** du client, tel qu'il doit apparaître dans les outils ;
- le **modèle front** du dépôt : `next`, `nuxt`, `sveltekit`, `symfony` ou `vanilla`. Proposez celui qui correspond à la demande, avec sa raison en une ligne ;
- l'**adresse du site**, s'il en a déjà une (sinon `https://<identifiant>.invalid` en attendant) ;
- un **identifiant** court, seulement si celui tiré du nom serait ambigu (sigle, nom très long).

## 2. Préparer la commande

Dans la description de la tâche, la ligne exacte, prête à copier :

```
client nouveau "<Nom>" --modele <modèle> [--slug <identifiant>] [--url <adresse>]
```

Dites ce qu'elle crée : Kimai (client et projet), Dolibarr (tiers), Forgejo (organisation, équipe agents, dépôt forké du modèle), Penpot (projet), Teable (valeur « Client » des tickets), GlitchTip (projet d'erreurs), Matomo (site), Paperclip (projet du client, avec son dépôt). Elle se relance sans doublon. Passez la tâche en revue, assignée à Humain.

## 3. Après le lancement

Humain colle la sortie : une ligne par outil, avec son lien. Vous :

- vérifiez que les **huit lignes** sont là. Un outil absent : dites lequel, Humain relance la même commande ;
- créez l'**étiquette** du client (règle « Les étiquettes client » de vos consignes) ;
- rattachez au projet Paperclip du client les tâches existantes qui le concernent ;
- notez en mémoire le nom, l'identifiant et le modèle du client.

## Compte rendu

Un commentaire court : les liens, ce qui reste à Humain (contrat, devis, accès du client à ses outils), et ce que vous ne savez pas.
