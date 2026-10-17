# facture

## Ce que c'est

Brouillons de factures [Dolibarr](../services/dolibarr.md) à partir des temps [Kimai](../services/kimai.md), en ligne de commande. `facture brouillon CLIENT --du --au` prend les temps facturables, non exportés et pas déjà dans une facture, et fait une ligne par activité et par taux horaire : le service Dolibarr de même nom (« Audit RGAA » → `AUDIT-RGAA`), au prix du temps dans Kimai (pour un agent : coût API de ses runs + marge, relevé par [temps-agents](temps-agents.md)), paiement à 30 jours. Les ids des temps couverts sont notés dans la note privée de la facture. Les temps d'un ticket au forfait en sont exclus : `facture devis N` le facture depuis son devis signé, en couvrant ses temps Kimai, et affiche l'écart entre heures devisées et passées. `facture brouillon --ticket N` facture les seuls temps d'un ticket au réel (ce que fait l'aiguillage au statut « Validé client »), en forfaits comme le devis : « Cadrage » (les runs du Cadreur), « Pilotage » (mes temps du ticket sur l’activité Pilotage, au moins 0,5 h), un forfait par métier (heures de run × prix, au moins 0,5 h), « Recette automatisée » si le Gardien ou le Contrôleur Visuel ont travaillé sur le ticket, « Relecture et validation » (mes autres temps du ticket, au moins 0,5 h). Mes heures sont facturées au taux payé majoré de `marge-humain` (`donnees/tarifs.conf`) ; mes temps du ticket ne sont pas facturés une seconde fois. `facture liste` et `facture voir` relisent, `facture marquer ID` passe en « exportés » dans Kimai les temps d'une facture validée. Valider, envoyer et encaisser se font dans Dolibarr, par moi : les agents ne font que des brouillons. `facture aide` liste les commandes.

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
