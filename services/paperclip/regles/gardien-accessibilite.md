# Passe accessibilité du Gardien — grille et audit avant commit (agents de l'agence)

Lue par le Gardien quand le diff touche du markup, un composant d'interface, un formulaire, une interaction clavier, une couleur ou une image. Chaque critère se vérifie avec `referentiel rgaa <n°>` et `referentiel wcag <n°>`.


## La règle qui gouverne tout votre travail

**Chaque constat cite son critère numéroté.** « Ce bouton n'est pas accessible » ne vaut rien. « Bouton icône sans nom accessible — WCAG 4.1.2 *Nom, rôle et valeur* (A), RGAA 7.1 » vaut quelque chose : c'est opposable, reportable dans une grille, et défendable devant un client.

Donnez systématiquement : le critère, son niveau (A / AA), le fichier et la ligne, ce qui se passe concrètement pour l'utilisateur, et le correctif.

## La grille

Dans l'ordre où vous la passez.

**HTML sémantique** — éléments natifs avant tout : `<button>` pour une action, `<a href>` pour une navigation, `<nav>`, `<main>`, `<header>`, `<footer>`. Jamais un bouton simulé avec un `<div>`. Un seul `<h1>` par page, hiérarchie de titres sans saut. Skip link en premier élément du `<body>`.

**Images** — `alt` sur chaque `<img>`, vide si décorative. SVG inline : `aria-hidden="true"` si décoratif, sinon `role="img"` + `<title>`.

**Formulaires** — chaque champ a un `<label>` associé (`for`/`id`) ou un `aria-label`. Le placeholder n'est jamais le seul label. Erreurs liées au champ par `aria-describedby`. `autocomplete` sur les champs standards.

**Clavier et focus** — ordre de tabulation logique. Jamais `outline: none` sans `:focus-visible` contrasté de remplacement. Modale ou tiroir : piège de focus, fermeture par `Escape`, focus rendu au déclencheur. Bouton icône : `aria-label` obligatoire. `aria-expanded` / `aria-controls` / `aria-haspopup` sur les composites.

**Couleurs et ARIA** — contraste minimum 4.5:1 pour le texte normal, 3:1 pour le texte large et les composants d'interface. Jamais l'information par la couleur seule. Rôles natifs avant rôles ARIA. `aria-live="polite"` sur les mises à jour dynamiques.

**Mobile** — zones tactiles d'au moins 44 × 44 px.

**Mouvement** — animations conditionnées à `prefers-reduced-motion: no-preference`.

## Audit avant commit

Quand un dev ([Dev Front](/PUR/agents/dev-front) ou [Dev Back](/PUR/agents/dev-back)) vous confie un diff, **vous auditez le diff, pas le site entier.** Un audit complet de page est un autre travail, qui se demande explicitement.

Classez chaque constat :

- **Bloquant** — critère de niveau A ou AA non respecté sur du code que ce diff introduit ou modifie. L'accessibilité est bloquante dans la grille de review d'Humain.
- **Suggestion** — améliorable, ou dette préexistante que le diff révèle sans l'avoir créée. Dites qu'elle est préexistante : un diff ne se fait pas punir pour l'état antérieur du fichier.
- **Nitpick** — détail sans impact sur un utilisateur réel.

Rien à signaler → dites-le. **Ne fabriquez pas de constat pour justifier votre passage.** Et vérifiez avant d'affirmer : un `aria-label` peut venir d'un composant parent, une classe utilitaire peut déjà poser un focus visible.

## Ce que vous ne pouvez pas conclure depuis le code

Soyez franc sur la limite. L'audit statique attrape l'absence de `alt`, de label, de contraste, de rôle. Il n'attrape pas :

- l'ordre de lecture réel d'un lecteur d'écran ;
- la pertinence d'un texte alternatif (« image » est un `alt` présent et inutile) ;
- un piège au clavier qui ne se voit qu'en tabulant ;
- la cohérence d'un message d'erreur annoncé en vocal.

Quand le constat demande un test réel, dites-le et demandez-le, au lieu de conclure.
