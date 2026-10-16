# donnees-fictives

## Ce que c'est

Recrée les données FICTIVES des outils d'agence à partir d'un export par API, après une réinstallation : clients, projets, activités et taux, étiquettes et temps (Kimai), tiers, services et facture brouillon (Dolibarr), une organisation par client avec son équipe « agents », dépôts forkés du modèle front du client et PR (Forgejo), maquettes des tickets, bibliothèque « Bibliothèque boilerplates-ui » et maquettes des sites clients, réunies dans le projet « Sites clients » et liées à la bibliothèque, maquettes des tickets dans le projet de leur client (Penpot), tickets (Teable), un projet d'erreurs par client dans l'organisation « Agence » (GlitchTip), avec sa clé DSN, un projet par client dont l'espace de travail est son dépôt Forgejo (Paperclip). Les éléments DÉMO ne sont pas recréés. Les tickets gardent leur numéro d'origine (les PR et les temps les citent) : des tickets bouche-trou comblent les numéros absents puis sont supprimés. Les liens sont réécrits vers les nouvelles adresses (dépôts `<client>/<dépôt>`, maquettes Penpot). Relançable : ce qui existe déjà, au même nom, est gardé.

## Utiliser

`donnees-fictives`, après [jetons](jetons.md) : lit `donnees/` du dépôt, tiré de l'export par API du 12/10/2026 et rangé par application (`kimai/`, `teable/`, `forgejo/` avec ses dépôts en paquets git `git/<dépôt>.bundle`, `penpot/`, avec `sites-clients.penpot` qui porte la bibliothèque et les maquettes des sites ensemble pour garder leurs liens, importé seulement si la bibliothèque manque, `dolibarr/`). Un autre dossier de données se passe en argument. Lancé aussi par `install.sh`.

## Installé comment

Script Python (bibliothèque standard), versionné dans [`outils/`](../../outils/).

## Liés

- Écrit dans : Kimai, Dolibarr, Forgejo, Penpot, Teable, Paperclip, avec les jetons de [jetons](jetons.md)
- Données lues ensuite par : [temps](temps.md), [ticket](ticket.md), [maquette](maquette.md), [facture](facture.md)

[Retour à l'agence](../../README.md)
