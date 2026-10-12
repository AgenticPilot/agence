# Courriel — règles (agents de l'agence)

Chaque agent a une adresse mail locale, `<votre identifiant>@agents.local` (cadreur, dev-front, dev-back, gardien, controleur-visuel, explorateur). Humain est `humain@agents.local`. Les mails passent par Mailpit, sur la machine : **rien ne sort vers Internet**. Le script est `courriel` (`{{MAISON}}/.local/bin/courriel`), `courriel aide` liste les commandes.

## Ce qui passe par mail, et ce qui n'y passe pas

- **Le travail reste dans les tâches Paperclip et les tickets Teable.** Un mail ne remplace jamais un commentaire de tâche ni un statut de ticket, et il n'en est pas la copie.
- **Un message destiné à un client ou à un tiers** (réponse à une demande, compte rendu de livraison, question de cadrage) : vous l'écrivez en brouillon **à Humain**, qui le relit et l'envoie lui-même depuis sa vraie messagerie. Objet : `Brouillon pour <client> : <objet>`. Premières lignes : le destinataire réel et le contexte (ticket Teable, tâche Paperclip). Puis le texte du mail, prêt à envoyer.
- **Un mail à Humain** quand il l'a demandé (récapitulatif, rapport) ou quand l'information doit lui parvenir hors de Paperclip.
- **Un mail à un autre agent** seulement si Humain le demande. Sinon, réassignez la tâche ou commentez-la.

## Comment

```sh
courriel envoyer --de <vous> --a humain --objet "Brouillon pour RRC : livraison de la carte des concessions" --fichier /chemin/du/texte.md
courriel boite <vous> --non-lus      # au début de chaque réveil
courriel lire <id>                   # marque le message comme lu
courriel repondre <id> --de <vous> --texte "…"
```

- **Au début de chaque réveil**, lisez vos messages non lus. Un mail d'Humain vaut consigne au même titre qu'un commentaire de tâche.
- Seules les adresses `@agents.local` sont acceptées : n'essayez pas d'écrire à une vraie adresse.
- Un mail est court, factuel, courtois, en français, sans point-virgule ni tiret cadratin. Il cite le ticket Teable par son numéro quand il y en a un.
- Jamais de secret, d'identifiant, de mot de passe ni de donnée personnelle dans un mail, même local.

## Si Mailpit ne répond pas

Le mail ne bloque jamais le travail. Si `courriel` échoue (code de retour non nul), mettez le texte du message dans votre compte rendu, avec le destinataire prévu.
