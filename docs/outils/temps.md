# temps

## Ce que c'est

Chronomètres [Kimai](../services/kimai.md) en ligne de commande : lister clients, projets et activités, démarrer et arrêter un chronomètre, voir les temps du jour. Les agents Paperclip de l'organisation « Agence » s'en servent pour chronométrer chaque tranche de travail, chacun avec son propre jeton Kimai (`--agent dev-front` ou variable `TEMPS_AGENT`, jeton `~/.config/agents/<agent>/kimai`), donc sous son utilisateur : leurs temps portent l'étiquette « agent », je les relis puis je verrouille la semaine dans Kimai. Les utilisateurs des 7 agents de l'organisation Paperclip « Agence » existent depuis le 11/10/2026 (outils réservés à cette compagnie depuis le 12/10/2026), sans mot de passe utilisable. `temps demarrer` refuse s'il y a déjà un chronomètre en cours pour le même jeton : deux temps ne se chevauchent pas. `temps aide` liste les commandes.

## Installé comment

Script maison, versionné dans [`outils/`](../../outils/), avec un lien symbolique dans `~/.local/bin` ; jetons dans `~/.config`, revenus avec sa sauvegarde. Le jeton d'API se crée dans Kimai (profil, jetons d'accès) et se range dans `~/.config/kimai/jeton`, droits 600. L'étiquette « agent » doit exister dans Kimai.

## Où sont les fichiers

`~/.local/bin/temps`, jeton `~/.config/kimai/jeton` (le mien), `~/.config/agents/<agent>/kimai` (un par agent, créés le 12/10/2026). Kimai par défaut sur `http://127.0.0.1:8010`, une autre machine par la variable `KIMAI_URL`.

## Le retirer

Supprimer la commande, le jeton, et révoquer le jeton dans Kimai.

## Liés

- Écrit dans : [Kimai](../services/kimai.md)
- Appelé par : la règle « chronométrer » des agents Paperclip
- Voir aussi : pomodoro (dépôt installation, `logiciels/scripts-maison/pomodoro.md`), le minuteur de bureau
- Tourne avec : `curl` et jq (dépôt installation, `logiciels/developpement/jq.md`)

[Retour à l'agence](../../README.md)
