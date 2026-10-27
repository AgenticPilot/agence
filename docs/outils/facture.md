# facture

## Ce que c'est

Brouillons de factures [Dolibarr](../services/dolibarr.md) à partir des temps [Kimai](../services/kimai.md), en ligne de commande. `facture brouillon CLIENT --du --au` prend les temps facturables, non exportés et pas déjà dans une facture, et fait une ligne par activité et par taux horaire : le service Dolibarr de même nom (« Audit RGAA » → `AUDIT-RGAA`), au prix du temps dans Kimai (pour un agent : coût API de ses runs + marge, relevé par [temps-agents](temps-agents.md)), paiement à 30 jours. Les ids des temps couverts sont notés dans la note privée de la facture. Les temps d'un ticket au forfait en sont exclus : `facture devis N` fait sa facture de solde : les lignes de son devis (validé ou signé), liée au devis, en couvrant ses temps Kimai, moins ses acomptes, et affiche l'écart entre heures devisées et passées. Un projet livré en itérations (lots `k.x` de la fiche) se facture par acomptes : `facture acompte N [--iteration K]` fait le brouillon de facture d'acompte (type acompte, lié au devis) d'une itération validée, d'un montant égal à sa part dans le devis (`devis N --iterations`), une seule fois par itération ; c'est ce que fait l'aiguillage au statut « Itération validée ». Au solde, chaque acompte doit être validé ; il est converti en remise puis déduit. Dolibarr refuse par l'API de convertir un acompte déjà marqué payé : la conversion se fait alors dans Dolibarr (« Convertir en réduction future »), puis on relance. `facture brouillon --ticket N` facture les seuls temps d'un ticket au réel (ce que fait l'aiguillage au statut « Validé client »), en forfaits comme le devis : « Cadrage » (les runs du Cadreur), « Pilotage » (mes temps du ticket sur l’activité Pilotage, au moins 0,5 h), un forfait par métier (heures de run × prix, au moins 0,5 h), « Recette automatisée » si le Gardien ou le Contrôleur Visuel ont travaillé sur le ticket, « Relecture et validation » (mes autres temps du ticket, au moins 0,5 h). Mes heures sont facturées au taux payé majoré de `marge-humain` (`donnees/tarifs.conf`) ; mes temps du ticket ne sont pas facturés une seconde fois. `facture liste` et `facture voir` relisent, `facture marquer ID` passe en « exportés » dans Kimai les temps d'une facture validée. Valider, envoyer et encaisser se font dans Dolibarr, par moi : les agents ne font que des brouillons. `facture aide` liste les commandes.

Dans Dolibarr (12/10/2026) : modules Tiers, Produits, Services, Factures et API REST ; société « Agence (FICTIF) », à compléter ; un tiers par client Kimai ; un service par activité Kimai, 78,57 €/h, Audit RGAA 100 €/h.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` ; jetons dans `~/.config`, revenus avec sa sauvegarde. La clé API se crée dans Dolibarr (fiche utilisateur, onglet clé API, module API REST actif) et se range dans `~/.config/dolibarr/jeton`, droits 600. Le jeton Kimai est celui de [temps](temps.md).

## Où sont les fichiers

`~/.local/bin/facture`, clés `~/.config/dolibarr/jeton` et `~/.config/kimai/jeton`. Dolibarr par défaut sur `http://127.0.0.1:8020` (`DOLIBARR_URL`), Kimai sur `http://127.0.0.1:8010` (`KIMAI_URL`), lien de relecture affiché avec le nom MagicDNS de la machine (`DOLIBARR_LIEN`).

## Le retirer

Supprimer la commande, la clé, et la régénérer dans Dolibarr.

## Liés

- Écrit dans : [Dolibarr](../services/dolibarr.md)
- Lit : [Kimai](../services/kimai.md), et y marque les temps exportés
- Voir aussi : [temps](temps.md), qui produit les temps facturés
- Tourne avec : `curl` et jq (dépôt installation, `logiciels/developpement/jq.md`)

[Retour à l'agence](../../README.md)
