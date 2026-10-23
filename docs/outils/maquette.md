# maquette

## Ce que c'est

Maquettes d'un ticket dans [Penpot](../services/penpot.md), en ligne de commande. `maquette creer N [--page P]` ajoute une page au fichier Penpot du client (nommée par `--page`, sinon d'après le titre du ticket sans préfixe ni verbe de production, pour un fichier présentable au client) (un seul fichier par client, à son nom, dans le projet « Sites clients », créé s'il manque) et la lie au ticket (champ « Maquette », par [ticket](ticket.md)). `maquette ecran` ajoute un plan de travail (360 x 640 par défaut), `maquette bloc` un rectangle nommé dans un écran, `maquette image` un écran à la taille d'une capture PNG (maquette tirée du code), `maquette voir` liste écrans et blocs. `maquette composants` liste les composants des bibliothèques partagées de l'équipe, `maquette composant` en pose une copie liée dans un écran (`--texte` pour son libellé) et relie le fichier à la bibliothèque, `maquette bibliotheque FICHIER.penpot` importe une bibliothèque dans le projet « Bibliothèques » et la partage (refusé si elle existe déjà : la remplacer casserait les copies liées). `maquette identite N` pose dans le fichier les couleurs et les styles de texte de la fiche d'identité du client (`~/.config/memoire/pro/reference/identites/<client>.json`, établie par le Directeur Artistique), `maquette texte` ajoute un texte libre dans un style de l'échelle de la fiche, `maquette remplir` change la couleur d'un bloc, `maquette construire N plan.json` construit d'un coup tous les écrans d'un plan JSON (blocs, textes, visuels), `maquette depuis-url N URL --page P` tire la maquette d'une page déjà codée (relevé de la page rendue dans Chromium, à chaque largeur, puis construction ; le plan reste retouchable), `maquette chevauchements N` liste les éléments d'un même écran qui se recouvrent sans que l'un contienne l'autre (code de retour 1 s'il y en a ; les coins de moins de 5 px sont ignorés), `maquette visuel` pose une image (PNG, JPEG, WebP ou SVG, par exemple une illustration dessinée en SVG) dans un bloc qu'elle remplit, `maquette photos "recherche"` télécharge des photos libres (CC0 ou domaine public, par Openverse, sans clé) avec leurs crédits dans `credits.md`, `maquette supprimer N "Écran"` retire un écran et tout son contenu, `maquette supprimer N "Écran" "Nom"` tous les objets de l'écran portant ce nom (doublons, bloc mal posé) ; partout, une couleur peut être un rôle de la fiche (`primaire`, `accent`, `surface`…). Le procédé du Graphiste est la skill `maquette` de l'organisation. Le fichier d'un ticket se retrouve par son champ « Maquette ». `maquette aide` liste les commandes.

Les agents passent `--agent <id>` (ou `MAQUETTE_AGENT`) : la commande prend alors leur jeton, `~/.config/agents/<id>/penpot`. Seul le graphiste est éditeur dans l'équipe « agence » ; les autres agents sont lecteurs (voir, inspecter les valeurs, commenter), Penpot refuse leurs écritures et la commande le dit. Le jeton administrateur n'est pas monté dans le conteneur Paperclip.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` ; jetons dans `~/.config`, revenus avec sa sauvegarde. Le jeton d'accès se crée dans Penpot (réglages du compte, jetons d'accès, option `enable-access-tokens` du compose) et se range dans `~/.config/penpot/jeton`, droits 600.

## Où sont les fichiers

`~/.local/bin/maquette`, jeton `~/.config/penpot/jeton` (le mien), `~/.config/agents/<id>/penpot` (agents, créés par [jetons](jetons.md)). Penpot par défaut sur `http://127.0.0.1:9001` (variable `PENPOT_URL`), liens écrits avec le nom MagicDNS de la machine (`PENPOT_LIEN`), équipe « agence » (`PENPOT_EQUIPE`).

## Le retirer

Supprimer la commande, le jeton, et révoquer le jeton dans Penpot.

## Liés

- Écrit dans : [Penpot](../services/penpot.md), et le champ « Maquette » de [Teable](../services/teable.md) par [ticket](ticket.md)
- Tourne avec : Python (dépôt installation, `logiciels/developpement/python.md`) (bibliothèque standard)

[Retour à l'agence](../../README.md)
