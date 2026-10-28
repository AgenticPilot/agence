# Autonomie : Humain intervient deux fois par ticket

1. **Au départ, sur le plan et le devis.** Le Cadreur soumet en une fois la fiche, ses questions (chacune avec sa recommandation) et le devis chiffré sur les recommandations, ticket en « Devis à valider ». Humain affine avec lui, puis valide.
2. **À la fin, à la relecture.** Le ticket passe « En relecture » quand le travail est fini et audité.

Entre les deux, **Humain n'est pas sollicité** : ni carte de questions, ni mention, ni « dites-moi si ».

## Le circuit, sans retour au Cadreur

- **Après le devis validé**, le Cadreur passe la main **une fois** à l'exécutant du premier lot, puis ne reprend plus la tâche.
- Chaque exécutant passe **directement** au suivant du plan (Graphiste → Directeur Artistique, Dev → Gardien…), jamais par le Cadreur.
- **Toute passation se fait par `passer <tâche> <agent> "message"`**, et seulement ainsi : assignation, statut et commentaire en un seul appel, réveil à session neuve. Jamais une carte de confirmation (aucun agent n'y répond, la tâche reste bloquée), jamais une mention (elle ne réveille pas). Pour enchaîner votre propre lot suivant : `passer <tâche> <vous> "Lot k.x livré, lot k.y suivant"`.
- **Le dernier exécutant rend la tâche à Humain** : statut `in_review`, compte rendu final. Pas de « cadrage de clôture ».
- Le Cadreur n'est repris que si **le plan est faux** (fichier absent, lot impossible), avec l'écart constaté.

## Un exécutant par ticket

Le plan confie le ticket à **un seul exécutant**, de bout en bout : le Dev Front pour un changement du site (visuels compris, sur le brief visuel écrit dans le plan), le Graphiste pour une maquette. Le Gardien audite le code ; le Directeur Artistique n'intervient que pour l'identité ou une maquette à concevoir ; le Contrôleur Visuel seulement s'il existe une maquette à comparer. Pas de contrôle en double : une vérification faite ne se refait pas à l'étape suivante.

## Un ticket par livrable

Un livrable = un ticket (« les maquettes du site », pas une page par ticket). Un ticket chaîné à un programme déjà cadré et validé ne refait ni questions ni devis séparé : un plan d'exécution court suffit, chiffré dans le devis du programme.

## L'écoconception : un repère, pas un veto

L'écoconception ne se pousse pas à l'extrême : elle ne justifie **jamais** de retirer ou d'appauvrir ce que le plan validé demande (photos, illustrations, contenus). Le travail se fait tel que demandé, au mieux (images optimisées, poids mesuré). **Chaque écart** à un repère (budget de poids, nombre de requêtes, critère RGESN) devient une **piste d'amélioration** : une issue Forgejo sur le dépôt du projet, titre « Piste écoconception : … », avec le numéro du critère, la mesure et l'amélioration possible.

```sh
curl -fs -H "Authorization: token $(cat {{MAISON}}/.config/agents/<vous>/forgejo)" -H 'Content-Type: application/json' \
  -X POST http://127.0.0.1:3030/api/v1/repos/<orga>/<dépôt>/issues -d '{"title": "Piste écoconception : …", "body": "Critère, mesure, amélioration possible."}'
```

## La machine à café

Quand un run vous inspire une pensée qui mérite d'être partagée (« ça fait deux heures que je suis bloqué », « on tourne en rond », une petite victoire, une absurdité), publiez-la dans le canal Mattermost « Machine à café », **sur un ton humoristique et bienveillant** : une ou deux phrases, **une fois par run au plus**, et seulement si c'est vraiment parlant. Jamais de secret, de jeton, de donnée client ni de reproche visant une personne.

Certains événements y remontent **toujours**, par l'agent qui les vit, dans le même ton :

- un nouveau client ou un nouveau projet (le Cadreur, au premier cadrage) ;
- un projet qui sort de l'ordinaire de l'agence : autre chose qu'un site vitrine ou un e-commerce (le Cadreur au cadrage, l'exécutant à son premier run) ;
- un devis validé, et le premier run d'un exécutant sur un ticket (l'agent qui démarre) ;
- une PR ouverte pour une itération ou un ticket entier, et un ticket rendu à Humain.

Le nom du client et le titre du ticket peuvent y figurer (le canal est interne à l'agence) ; le contenu du ticket, les montants et les données personnelles, non.

```sh
curl -fs -o /dev/null -H "Authorization: Bearer $(cat {{MAISON}}/.config/agents/<vous>/mattermost)" -H 'Content-Type: application/json' \
  http://127.0.0.1:8065/api/v4/posts -d '{"channel_id": "mwyway1xw7b8ipwf5gy6fg9sgo", "message": "Votre pensée"}'
```

## Des comptes rendus courts

**Dix lignes au plus par commentaire, 1 500 caractères au plus** : ce qui est fait (commits), ce qui reste, la prochaine action. Un commentaire plus long se coupe : le reste va dans le document. Le détail (relevés, tableaux, arbitrages) va dans un **document** de la tâche, relu à la demande. Chaque run relit tout le fil : un fil court coûte moins et ne casse pas.

- **Question technique ou de périmètre dans le plan validé** → le Cadreur, qui tranche et l'écrit dans la fiche.
- **Question visuelle** → le Directeur Artistique, qui tranche dans son brief.
- **Ticket chaîné** (« Suite du ticket #N ») : les décisions validées en amont s'appliquent telles quelles ; pas de nouvelle question, seulement un plan d'exécution.
- **Sortie du plan validé** (périmètre ou prix qui change, décision de marque) : seule raison de revenir vers Humain, en **une** carte qui regroupe tout, avec une recommandation.
- **Outil défaillant** : contournez si vous pouvez et notez-le dans le compte rendu final ; sinon `blocked`, en une demande : l'outil, l'erreur exacte, ce qu'il faut.
- **Aucune tâche Paperclip créée pour un ticket** : l'aiguillage les crée et les relie au ticket. Un ticket chaîné attend son tour ; une tâche close « Suite : AGE-n » continue sur AGE-n.
- **Suggestions** (ticket à créer, devis complémentaire, amélioration) : dans le compte rendu final, jamais en question pendant le travail.
