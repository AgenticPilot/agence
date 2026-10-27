# devis

## Ce que c'est

Brouillon de devis Dolibarr tiré de la fiche de cadrage d'un ticket (document `fiche-de-cadrage` de sa tâche Paperclip, tableau de la section 8), **au forfait ou au réel** (`--forfait`, `--reel`). Le client voit des forfaits, sans taux horaire, dans cet ordre :
- **Cadrage** : runs du Cadreur relevés sur le ticket (coût API + marge), au moins 0,5 h de son taux ;
- **Pilotage** : 0,5 h, plus les lots d'Humain de la fiche, plus 0,05 h par question posée, plafonné à 2 h ;
- **un forfait par métier** (Direction artistique, Graphisme, Développement front, Développement back, Contrôle qualité…), avec ses sous-tâches : heures de run × prix horaire de l'agent (moyenne mesurée de ses temps relevés : coût API + marge), au moins 0,5 h ; au forfait, les heures sont majorées selon la confiance du lot ;
- **Recette automatisée** : forfait fixe (25 € HT) si le ticket a un lot pour le Gardien ou le Contrôleur Visuel, il couvre la machine des audits ;
- **Relecture et validation** : 0,5 h, plus 0,05 h par lot d'agent, plafonné à 2 h.

Quand la fiche numérote ses lots par itération (`k.x`, `0.x` pour les lots communs), le devis note en privé la part de chaque itération (`Calcul.iterations`) : valeur de ses lots (heures, marge de risque comprise au forfait, × prix horaire de l'exécutant) rapportée à celle de tous les lots d'itération ; lots communs et forfaits fixes se répartissent ainsi au prorata. `devis N --iterations` la donne en JSON, recalculée avec les prix du devis s'il est plus ancien, et sert à `facture acompte`. La fiche est lue dans la tâche du ticket, ou, pour une tâche de suite sans documents, dans sa copie du champ « Cadrage ».

Pilotage et relecture sont facturés au taux payé (salaire minimal net ÷ heures × coefficient employeur, 53,33 €/h, pour 150 h par mois) majoré de `marge-humain` (40 %), pour pouvoir les confier à un freelance avec une marge. Tous les réglages sont dans `donnees/tarifs.conf`, le détail du calcul dans la note privée du devis (`Calcul : {…}`, lu par `calibrage`). La note publique du devis reprend le ticket : titre, besoin (description), ce qui est prévu (spécifications), hors périmètre, mode de facturation. Les heures des agents sont des heures de run. Le ticket reçoit le mode (champ Facturation), le temps estimé devisé et le lien du devis. Au forfait, le ticket se facture au devis (`facture devis N`) ; au réel, au temps passé (`facture brouillon`). Je relis, je valide et j'envoie dans Dolibarr.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` et un montage en lecture seule dans le conteneur Paperclip.

## Où sont les fichiers

Réglages : `donnees/devis.conf` (marges de risque, exécutants) ; prix horaires mesurés sur les temps relevés par [temps-agents](temps-agents.md).

## Le retirer

Supprimer la commande et son lien dans `~/.local/bin`.

## Liés

- Écrit dans : Dolibarr (devis brouillon, module Propositions commerciales) ; lit Kimai, Teable, Paperclip
- Tourne avec : Python 3, PyYAML

[Retour à l'agence](../../README.md)
