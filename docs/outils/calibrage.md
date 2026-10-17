# calibrage

## Ce que c'est

Facteurs de correction des estimations, tirés des tickets terminés ou validés par le client : médiane de réel / estimé, globale, par client et par exécutant. Trois facteurs par exécutant : **heures** (lots de la fiche contre ses temps `#N`), que le Cadreur applique à ses heures ; **taux** (coût API réel par heure contre prix horaire du devis), que `devis` applique au prix horaire ; **coût** (montant réel facturable contre coût estimé), qui combine les deux et sert à juger la justesse des devis. Un facteur ne s'applique qu'à partir de 3 tickets ; `--json` donne les facteurs à `devis`. `--client C` détaille les tickets d'un client. Lecture seule.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Aucun fichier : il lit Teable (estimé, passé), Kimai et les fiches de cadrage dans Paperclip.

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Appelé par : le Cadreur (section 8 de la fiche) ; à lancer après `ticket synchro`
- Tourne avec : Python 3

[Retour à l'agence](../../README.md)
