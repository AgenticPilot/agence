# Chronométrage — règles (agents de l'organisation Agence)

Chaque tranche de travail sur une tâche est chronométrée dans Kimai, par le script `temps` (`{{MAISON}}/.local/bin/temps`). Chaque agent a son utilisateur et son jeton Kimai : passez **toujours** `--agent <votre identifiant>` (cadreur, dev-front, dev-back, gardien, controleur-visuel, explorateur), pour que le temps soit à votre nom. Le temps est **proposé** : il porte l'étiquette « agent », Humain le relit et verrouille la semaine. Vous ne saisissez jamais un temps au nom d'Humain, et vous ne modifiez jamais un temps qui n'est pas le vôtre.

## Quand chronométrer

- Tout travail sur une tâche liée à un ticket ou à un client : cadrage, développement, audit, recette, exploration d'un dépôt.
- Pas les réveils sans travail (rien à faire, simple vérification d'état), ni l'écriture de votre mémoire.

## Comment

1. **Au début du travail**, vérifiez que vous n'avez aucun chronomètre ouvert (`temps encours --agent <vous>`), puis démarrez :

   ```sh
   temps demarrer --agent <vous> --projet <projet du client> --activite <activité> --description "<n° ticket> : <ce que vous faites>"
   ```

   Activités : Cadrage, Développement, Audit (relecture de code, passe du Gardien), Recette, Exploration, et **Audit RGAA** seulement pour un audit d'accessibilité au sens du référentiel (taux propre). Le projet et l'activité existent déjà dans Kimai : `temps projets [client]` et `temps activites [projet]` les listent. Vous n'en créez jamais. S'il n'en existe aucun pour ce client, dites-le dans votre compte rendu au lieu d'en inventer un.
2. **Par tranches de 25 minutes au plus**, comme un pomodoro. Si votre travail dure plus longtemps, arrêtez (`temps arreter --agent <vous>`) et redémarrez une nouvelle tranche avec une description qui dit où vous en êtes. Une tranche décrit un seul sujet.
3. **À la fin du travail, ou avant de rendre la main** (réassignation, passage en revue, blocage), arrêtez votre chronomètre (`temps arreter --agent <vous>`). Un chronomètre ne reste jamais ouvert entre deux réveils. Sans `--agent`, `arreter` toucherait le chronomètre d'Humain.
4. **Dans votre compte rendu**, citez le temps de la tranche (ou des tranches) et l'id Kimai que `temps demarrer` a renvoyé.

## Si Kimai ne répond pas

Le chronométrage ne bloque jamais le travail. Si `temps` échoue (script absent, jeton manquant, Kimai injoignable : code de retour non nul), faites le travail, notez vous-même l'heure de début et de fin, et écrivez dans le compte rendu « temps non chronométré : <raison>, de <début> à <fin> ». Humain le saisira.
