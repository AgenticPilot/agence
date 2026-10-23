---
name: maquette
description: Procédé fixe pour produire dans Penpot une maquette habillée à l'identité d'un client — fiche d'identité et contraste vérifiés d'abord, composants de la bibliothèque avant tout dessin, une seule signature (celle du Directeur Artistique), mobile d'abord, contrôles par numéro de référentiel, compte rendu au format fixe. À charger avant toute maquette d'une demande du Cadreur, et avant de reprendre ou corriger une maquette.
---

# Maquette habillée : le procédé

Une maquette se fabrique toujours dans le même ordre. L'originalité est décidée en amont, une fois par client, par le Directeur Artistique (la **signature** de sa fiche d'identité) ; votre travail est de l'appliquer avec rigueur, pas de la réinventer à chaque écran. Chaque étape a son contrôle : une étape qui échoue arrête la suite.

## 1. Le brief et la fiche

- Lisez le brief du Directeur Artistique sur la tâche, puis la fiche de cadrage en entier, critères d'acceptation compris : chaque écran répond à un critère, un critère sans écran est signalé. Pas de brief : la tâche retourne au Directeur Artistique.
- Lisez la fiche d'identité du client : `{{MAISON}}/.config/memoire/pro/reference/identites/<client>.json` (couleurs par rôle, typographies et échelle, rayons, espacements, ton, signature).
- **Pas de fiche : vous ne commencez pas.** Réassignez la tâche au Directeur Artistique en disant ce qui manque. Une fiche sans signature retourne aussi chez lui.

## 2. Le contraste

```sh
contraste <client>
```

Code de retour 1 : vous ne maquettez pas avec ces couleurs. La paire en échec et son critère (WCAG 1.4.3 ou 1.4.11) partent au Directeur Artistique.

## 3. Le fichier et l'identité

```sh
maquette creer N --agent graphiste        # si le ticket n'a pas encore de maquette
maquette identite N --agent graphiste     # couleurs et styles de texte de la fiche dans le fichier
```

## 4. Les composants, avant tout dessin

- `maquette composants [filtre] --agent graphiste` : la « Bibliothèque boilerplates-ui » d'abord, puis la bibliothèque du client s'il en a une.
- Vérifiez dans la carte du dépôt (`carte-depot <dépôt>`, ligne « Composants ») que le composant existe aussi dans le code.
- Un élément sans composant : la composition existante la plus proche, et l'écart signalé au Cadreur. Un nouveau composant se crée dans la bibliothèque du projet, jamais dans une maquette seule.

## 5. La construction, mobile d'abord

**Code source fourni : la maquette se tire du code.** Si la page existe déjà en code (dépôt du ticket, serveur de développement ou préprod), ne la redessinez pas :

```sh
maquette depuis-url N http://127.0.0.1:3130/services/ --page "Services" --largeurs 360,1280 --agent graphiste
```

L'outil relève la page rendue (blocs, textes, images) à chaque largeur et construit les écrans d'un coup ; le plan écrit (`plan.json`) se retouche puis se reconstruit (`maquette construire N plan.json`). Vous corrigez ensuite ce que le brief demande de changer, sans tout reprendre.

**Sans code : un plan, construit d'un coup.** Écrivez la page entière dans un `plan.json`, puis `maquette construire N plan.json` : un envoi pour tous les écrans, au lieu d'une commande par forme.

```json
{"ecrans": [{"nom": "Accueil 360", "largeur": 360, "hauteur": 2400, "fond": "fond", "elements": [
  {"type": "bloc", "nom": "Hero — fond", "x": 0, "y": 0, "l": 360, "h": 520, "couleur": "primaire"},
  {"type": "texte", "texte": "Titre exact de la fiche", "x": 16, "y": 96, "l": 328, "h": 80, "style": "titre-1", "couleur": "surface"},
  {"type": "visuel", "nom": "Hero — visuel", "x": 0, "y": 240, "l": 360, "h": 280, "image": "hero.svg"}]}]}
```

Un écran du plan qui existe déjà est remplacé. Les commandes unitaires (`bloc`, `texte`, `visuel`, `composant`, `remplir`) servent aux retouches.


**Une planche par point de rupture déclaré dans le thème du projet**, sans en omettre aucun (ligne « Points de rupture » de `carte-depot <dépôt>`, tirée du thème : variables, `@media`, MUI, Tailwind), plus une largeur mobile sous le premier, chaque planche nommée `<page> <largeur>`. Exemple pour des points de rupture à 640 et 1024 px : `Accueil 360`, `Accueil 640`, `Accueil 1024`. Avec `maquette depuis-url`, passez ces mêmes largeurs (`--largeurs 360,640,1024`).

```sh
maquette ecran N "Fiche produit 360" --largeur 360 --hauteur 1600 --agent graphiste
maquette composant N "Fiche produit 360" "Bouton/Primaire" 16 1500 --texte "Ajouter au panier" --agent graphiste
maquette texte N "Fiche produit 360" "Veste en lin, coupe droite" 16 360 --style titre-2 --largeur 328 --agent graphiste
maquette bloc N "Fiche produit 360" "Photo produit détourée" 0 64 360 280 --couleur surface --agent graphiste
maquette remplir N "Fiche produit 360" "Bandeau promo" --couleur accent --agent graphiste
```

- Les textes sont les vrais libellés de la fiche de cadrage, jamais de faux texte.
- Les couleurs sont des **rôles** de la fiche (`primaire`, `accent`, `surface`…), jamais une valeur inventée.
- Les espacements et les rayons viennent de la fiche ; les positions suivent la grille de ses espacements.
- **La signature** de la fiche apparaît là où elle le dit, une fois par écran au plus, sans inventer de composant. Rien d'autre n'est « original » : le reste suit la bibliothèque.

### Une maquette présentable au client

Le fichier se partage tel quel avec le client : **les noms se lisent comme un site, pas comme un ticket**.

- Pages : le nom de la section du site (`Accueil`, `Services, réalisations et contact`), jamais un numéro de ticket ni un verbe de production (`maquette creer N --page "Accueil"`).
- Écrans : `<page> <largeur>`, avec accents (`Réalisations 360`, `À propos 1280`).
- Éléments : un nom qui dit ce que c'est (`Hero — visuel`, `Carte réalisation`), jamais `Rectangle 12` ni un nom d'essai.
- Notes, conventions et essais de travail : sur la page `Notes internes (agence)`, jamais sur une page du client ; un écran d'essai se supprime avant de rendre la tâche.

### Les visuels

Une maquette sans image est un wireframe. Chaque emplacement d'image du brief (hero, illustration de section, vignettes, photo d'équipe…) reçoit un vrai visuel, du type que le brief du Directeur Artistique fixe :

- **Illustration dessinée** : vous écrivez un SVG dans le dossier du run, avec les seules couleurs de la fiche (valeurs hexadécimales de ses rôles), des formes simples tirées de la signature et du ton (aplats, motifs, courbes), sans texte dans l'image ; puis vous le posez.
- **Photo libre** : `maquette photos "recherche en anglais" --nombre 4 --orientation paysage` télécharge des photos du domaine public ou CC0 et leurs crédits (`credits.md`) ; vous retenez celle qui sert le ton, puis vous la posez.

```sh
maquette visuel N "Accueil 360" "Hero — visuel" 0 64 360 240 --image "$PAPERCLIP_RUN_SCRATCH_DIR/hero.svg" --agent graphiste
```

L'image est recadrée pour remplir le bloc. Jamais d'image trouvée ailleurs ni sans licence notée ; les crédits des photos vont au compte rendu.

## 6. Les contrôles

- **Aucun chevauchement** : `maquette chevauchements N` doit répondre « aucun chevauchement » avant de rendre la tâche (texte qui déborde de sa carte, bloc qui mord un texte).

Avant de rendre, vérifiez et citez :

- contraste des paires réellement utilisées : `contraste "#xxxxxx" "#yyyyyy"` pour une paire absente de la fiche ;
- cible tactile des éléments interactifs : 44 × 44 px au moins (`referentiel wcag 2.5.5`, niveau AAA, appliqué par l'agence) ;
- hiérarchie des titres sans saut (`referentiel rgaa 9.1`) ;
- information non portée par la seule couleur (`referentiel rgaa 3.1`) ;
- chaque critère d'acceptation a son écran.

## 7. Le compte rendu

Commentaire final, toujours dans cet ordre :

1. Adresse de la maquette (`maquette voir N` pour la liste).
2. Écrans produits et largeurs.
3. Composants utilisés ; écarts signalés (élément sans composant, critère sans écran).
4. Signature appliquée : où, et comment elle sert le ton de la fiche.
4 bis. Visuels posés : illustrations dessinées ou photos libres (crédits recopiés de `credits.md`).
5. Contrôles de l'étape 6, avec leurs numéros.
6. Ce que vous avez démarré et arrêté ; prochaine action (validation par le Directeur Artistique).

`ticket --par graphiste lier N --maquette <adresse>` si la maquette n'est pas encore liée au ticket.
