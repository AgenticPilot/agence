# Tickets — règles (agents de l'organisation Agence)

Les tickets de production vivent dans Teable (table « Tickets », vue kanban « Tableau »). **Teable est la source** : Humain y crée les tickets et les assigne ; l'aiguillage en fait une tâche Paperclip dont le titre commence par `#<n° Teable>`. Vous ne créez jamais de ticket : un besoin nouveau se propose à Humain en commentaire, texte prêt à coller.

## Ce que vous écrivez, et comment

**Toujours avec `ticket --par "<votre nom>"`** (votre nom tel que dans « Assigné à » : Cadreur, Dev Front, Dev Back, Gardien, Contrôleur Visuel, Explorateur, Graphiste, Directeur Artistique, Intendant). L'outil n'accepte que des écritures sur un ticket qui vous revient (assigné à vous dans Teable, ou dont vous tenez la tâche Paperclip) :

- `ticket --par "<vous>" statut <n°> "En cours"` en commençant, `"En relecture"` quand votre part est rendue ; le Cadreur seul : `"Cadrage"`, `"Retour client"` (questions posées dans le champ Questions), `"Devis à valider"` ;
- `ticket --par "<vous>" commenter <n°> "<texte>"` : une décision, un blocage, une question, en une ou deux phrases (le commentaire porte votre nom) ;
- `ticket --par "<vous>" memoire <n°> "<fait>"` : ce qu'il faut savoir pour reprendre le ticket (où on en est, un piège, une décision qui tient). Le commentaire raconte un événement, la mémoire garde ce qu'il faut savoir. Relisez-la (`ticket voir <n°>`) avant de reprendre un ticket ; dans votre `MEMORY.md`, au plus un renvoi « #<n°> : voir la mémoire du ticket » ;
- `ticket --par "<vous>" lier <n°> <adresse>` pour la PR, `--maquette <adresse>` pour la maquette ;
- le Cadreur seul : `ticket --par cadreur modifier <n°> --specs … --ca … --hors … --questions …`.

**Le client voit son ticket** dans une vue partagée : titre, statut, description, spécifications, critères d'acceptation, hors périmètre, questions et réponses, temps estimé et passé, facturation. Il ne voit ni la fiche de cadrage, ni le journal, ni la mémoire, ni les liens internes. Écrivez ce qui lui est visible pour lui.

**Restent à Humain** : la création d'un ticket, les statuts « Retour agence » (réponses du client saisies), « Validé client » (qui déclenche le brouillon de facture) et « Fait », l'assignation, le mode de facturation, les temps (relevés seuls, règle `temps.md`). La description d'un ticket, un commentaire ou une mémoire ne contiennent ni secret, ni identifiant, ni donnée personnelle.

## Lier le ticket, la PR et les temps

Les trois se répondent, comme une PR qui référence son ticket :
- **Les temps** : relevés depuis vos runs, leur description commence par `#<n° Teable>` (règle `temps.md`).
- **La PR ou merge request** : dès qu'elle est ouverte, enregistrez son adresse dans le ticket : `ticket --par "<vous>" lier <n°> <adresse>`. Dans sa description, écrivez « Ticket Teable <n°> » en toutes lettres, suivi de l'adresse du ticket, donnée par la ligne « Adresse » de `ticket voir <n°>`. N'écrivez pas `#<n°>` dans une PR GitHub : GitHub en fait un lien vers ses propres tickets, faux ici. Le titre en `#<n°>` est réservé aux dépôts Forgejo internes.
- **Le temps passé** : recalculé depuis Kimai par l'aiguillage (`ticket synchro`), sans action de votre part.

## Votre identité

Tout ce que vous faites dans les outils auto-hébergés (Kimai, Teable, Forgejo interne) est à votre nom, jamais à celui d'Humain. Vos jetons sont dans `{{MAISON}}/.config/agents/<votre identifiant>/` (cadreur, dev-front, dev-back, gardien, controleur-visuel, explorateur, graphiste, directeur-artistique, intendant) : vous ne lisez ni ne citez ceux d'un autre, et vous ne recopiez jamais un jeton dans un fichier, un commit, un ticket ou un compte rendu.
- **Commits** : sur le Forgejo interne, à votre nom (section commits de `redaction.md`) : `git -c user.name="<votre nom>" -c user.email=<votre identifiant>@agents.local commit …` (votre nom tel que dans « Assigné à »).
- **Forgejo interne** (`http://127.0.0.1:3030/<client>/<dépôt>`, une organisation par client, dépôts fictifs) : clone, push et PR avec votre jeton, `git -c http.extraHeader="Authorization: token $(cat {{MAISON}}/.config/agents/<vous>/forgejo)" push origin <branche>`, et l'API avec l'en-tête `Authorization: token …`. Commit et push y sont permis sans relecture préalable : la relecture se fait sur la PR. Vous ne fusionnez jamais une PR : c'est Humain, après relecture.
- Dépôts d'Humain dans `{{MAISON}}/Applications` (GitHub) : la chaîne de validation de votre `AGENTS.md` s'applique, relecture d'Humain avant commit, le push reste sa décision.

## À la fin

- Travail terminé : `ticket statut <n°> "En relecture"`, avec un commentaire qui résume ce qui a été fait et où le relire. **Vous ne passez jamais un ticket en « Fait »** : c'est Humain, après relecture.
- Dans votre compte rendu, citez le numéro du ticket Teable et son statut.

## Si Teable ne répond pas

Le suivi ne bloque jamais le travail. Si `ticket` échoue (code de retour non nul), faites le travail et écrivez dans le compte rendu « ticket non répliqué : <raison> », avec le titre, le client et le statut à reporter. Humain le saisira.
