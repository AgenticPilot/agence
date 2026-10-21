# temps-agents

## Ce que c'est

Chaque run terminé d'un agent du Paperclip de l'agence (réussi, en échec, ou annulé avec un coût : Paperclip annule le run d'un agent qui passe la main en fin de travail) devient un temps Kimai à son nom : début et fin réels du run, sans arrondi, quel que soit le jour ou l'heure. Son prix (montant fixe) est le coût API du run, relevé par Paperclip en dollars, converti au taux de référence de la BCE du jour, augmenté de la marge de `donnees/tarifs.conf`. La rémunération d'Humain est portée par ticket, en « Pilotage et relecture » (voir [devis](devis.md) et [facture](facture.md)). Le ticket se relie par le `#N` en tête du titre de la tâche, le client par le projet Paperclip ; une tâche sans projet ou un agent interne (l'intendant) donne un temps non facturable. Les agents ne chronomètrent donc plus eux-mêmes. `--essai` dit ce qui serait créé.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` ; lancé par l'[aiguillage](aiguillage.md) à chaque passage, suivi de `ticket synchro`.

## Où sont les fichiers

`~/.local/state/agence/temps-agents.json` (runs déjà relevés) et `taux-bce.json` (dernier taux BCE, pour les jours sans réseau). Réglages : `donnees/tarifs.conf` (marge, agents internes).

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`, et son appel dans l'aiguillage.

## Liés

- Écrit dans : [Kimai](../services/kimai.md) ; lit Paperclip (runs, tâches, projets) et le taux de la BCE
- Lu par : [facture](facture.md) (prix de chaque temps), [devis](devis.md) (prix horaire mesuré), [bilan-agence](bilan-agence.md)
- Tourne avec : Python 3

[Retour à l'agence](../../README.md)
