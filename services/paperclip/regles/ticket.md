# Tickets — règles (agents de l'organisation Agence), du 12/10/2026 au 11/11/2026

Pendant ce mois d'essai, chaque ticket qui vous est donné est **répliqué dans Teable** et suivi là, par le script `ticket` (`{{MAISON}}/.local/bin/ticket`). La table est « Tickets », vue kanban « Tableau » dans Teable. Humain décide à la fin du mois de la suite.

## Quand une tâche vous est donnée

1. **Cherchez s'il existe déjà** : `ticket liste --client <client>` (et `--statut Fait` si besoin). Un même ticket n'est jamais répliqué deux fois.
2. **S'il n'existe pas, créez-le** :

   ```sh
   ticket creer --titre "<n° du ticket d'origine> : <titre court>" --client <client> --agent "<votre nom>" \
     --priorite <Haute|Normale|Basse> --description "<le besoin en deux ou trois phrases, et la tâche Paperclip d'origine>"
   ```

   Votre nom est celui de la liste « Assigné à » : Cadreur, Dev Front, Dev Back, Gardien, Contrôleur Visuel, Explorateur. `ticket creer` affiche le numéro du ticket Teable : notez-le. Le client doit exister dans la liste (Batagora, Circuit Center, Cosidam, Jantes & Gommes, Oraki, PHL fast, Quai des Jantes, Radio Tuira, Repamoto, RRC, TID e-shop, Wering : clients fictifs ; Agence pour le travail interne) : vous n'en ajoutez jamais. S'il manque, dites-le dans votre compte rendu au lieu de créer le ticket. La description ne contient ni secret, ni identifiant, ni donnée personnelle.

## Pendant le travail

- **En commençant**, passez le ticket en cours : `ticket statut <n°> "En cours"`.
- **Chronométrez** selon la règle `temps.md`, et commencez la description du temps par `#<n° Teable>` pour relier le temps au ticket.
- **Un critère d'acceptation invérifiable, une spécification fausse ou incomplète** sur un ticket que vous avez créé : corrigez-le (`ticket modifier <n°> --ca "…"`, `--specs`, `--hors`, `--description`) et dites pourquoi en commentaire. Sur le ticket d'un autre, commentez seulement.
- **Une décision, un blocage, une question** : commentez le ticket (`ticket commenter <n°> "<texte>"`), en une ou deux phrases.
- **Ce que vous apprenez sur le ticket va dans le ticket**, pas dans votre `MEMORY.md` : où vous en êtes, ce qui reste, un piège rencontré, une décision qui tient pour la suite. `ticket memoire <n°> "<fait>" --agent "<votre nom>"` ajoute une ligne datée et signée au champ Mémoire. Relisez ce champ (`ticket voir <n°>`) avant de reprendre un ticket. Le commentaire raconte un événement, la mémoire garde ce qu'il faut savoir pour reprendre. Dans votre `MEMORY.md`, au plus un renvoi : « #<n°> : voir la mémoire du ticket ».
- Vous ne modifiez que les tickets qui vous sont assignés. Pour en confier un à un autre agent ou à Humain : `ticket assigner <n°> "<nom>"`, avec un commentaire qui dit pourquoi.

## Lier le ticket, la PR et les temps

Les trois se répondent, comme une PR qui référence son ticket :
- **Les temps** : la description de chaque temps Kimai commence par `#<n° Teable>` (règle `temps.md`).
- **La PR ou merge request** : dès qu'elle est ouverte, enregistrez son adresse dans le ticket : `ticket lier <n°> <adresse>`. Dans sa description, écrivez « Ticket Teable <n°> » en toutes lettres, suivi de l'adresse du ticket, donnée par la ligne « Adresse » de `ticket voir <n°>`. N'écrivez pas `#<n°>` dans une PR GitHub : GitHub en fait un lien vers ses propres tickets, faux ici. Le titre en `#<n°>` est réservé aux dépôts Forgejo internes.
- **Le temps passé** : après votre dernière tranche, `ticket synchro` recalcule depuis Kimai le temps passé de chaque ticket.

## Votre identité

Tout ce que vous faites dans les outils auto-hébergés (Kimai, Teable, Forgejo interne) est à votre nom, jamais à celui d'Humain. Vos jetons sont dans `{{MAISON}}/.config/agents/<votre identifiant>/` (cadreur, dev-front, dev-back, gardien, controleur-visuel, explorateur) : vous ne lisez ni ne citez ceux d'un autre, et vous ne recopiez jamais un jeton dans un fichier, un commit, un ticket ou un compte rendu.
- **Kimai** : `temps --agent <votre identifiant>` part avec votre jeton.
- **Commits** : sur le Forgejo interne, à votre nom (section commits de `redaction.md`) : `git -c user.name="<votre nom>" -c user.email=<votre identifiant>@agents.local commit …` (votre nom tel que dans « Assigné à »).
- **Forgejo interne** (`http://{{MACHINE}}:3030/<client>/<dépôt>`, une organisation par client, dépôts fictifs) : clone, push et PR avec votre jeton, `git -c http.extraHeader="Authorization: token $(cat {{MAISON}}/.config/agents/<vous>/forgejo)" push origin <branche>`, et l'API avec l'en-tête `Authorization: token …`. Commit et push y sont permis sans relecture préalable : la relecture se fait sur la PR. Vous ne fusionnez jamais une PR : c'est Humain, après relecture.
- Dépôts d'Humain dans `{{MAISON}}/Applications` (GitHub) : la chaîne de validation de votre `AGENTS.md` s'applique, relecture d'Humain avant commit, le push reste sa décision.

## À la fin

- Travail terminé : `ticket statut <n°> "En relecture"`, avec un commentaire qui résume ce qui a été fait et où le relire. **Vous ne passez jamais un ticket en « Fait »** : c'est Humain, après relecture.
- Dans votre compte rendu, citez le numéro du ticket Teable et son statut.

## Si Teable ne répond pas

Le suivi ne bloque jamais le travail. Si `ticket` échoue (code de retour non nul), faites le travail et écrivez dans le compte rendu « ticket non répliqué : <raison> », avec le titre, le client et le statut à reporter. Humain le saisira.
