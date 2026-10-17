# bilan-agence

## Ce que c'est

Chiffres de la semaine, sans modèle et sans rien écrire : par agent, jetons consommés et coût équivalent API, heures et montant facturables, rapport des deux ; par ticket, estimé contre passé avec les écarts au-delà de 30 % ; temps non facturable à part ; frais de fonctionnement observés contre ceux appliqués dans les taux ; agents au-delà de leur plafond de contexte. L'intendant le lit chaque lundi.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Aucun fichier.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Lit : Paperclip (coûts par agent et par modèle), Kimai, Teable, `contexte-agents`
- Tourne avec : Python 3

[Retour à l'agence](../../README.md)
