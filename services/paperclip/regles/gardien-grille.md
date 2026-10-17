# Grille de relecture du Gardien — code front (agents de l'agence)

Lue par le Gardien à chaque relecture d'un diff front. Le détail de chaque règle est dans la skill `standards-front` ; pour un diff back, la barre de qualité du Dev Back (hexagonale, DDD, typage strict, API Platform) et `referentiel psr` / `referentiel symfony`.

**Architecture.** Couche de routage sans logique ni composant : chaque route délègue à une vue de `domains/`. `domains/` pour le métier, `features/` pour les briques réutilisables et agnostiques, `core/` pour le socle. Sens des dépendances `domains/` → `features/` → `core/`, jamais l'inverse. Une feature qui connaît une entité métier est un domaine mal placé. Un domaine ne s'importe que par son `index.ts` public.

**Diff minimal.** Chaque ligne se justifie par le ticket. Les six pièges à relever et refuser : « tant que j'y suis », « pour la flexibilité future », « codage défensif », « modernisation », « cohérence » (toucher des fichiers non liés), « nettoyage » (supprimer ce qu'on suppose mort — **un usage introuvable peut être un câblage manquant**). Refacto, fonctionnalité et formatage ne se mélangent pas dans la même intervention.

**Abstractions.** Trois lignes similaires battent une abstraction prématurée : on attend la quatrième. Pas de hook générique, de factory ni de composant ultra-configurable sans besoin réel.

**Composants.** PascalCase, déclarés en constante fléchée (sauf pages et layouts Next.js qui gardent `export default function`). Une responsabilité, découpage au-delà de 150 lignes. Props typées, jamais de `any`. Pas de logique métier dans un composant de présentation → hook ou composable. Les composants reçoivent leurs données en props. Maximum deux niveaux de props drilling. `useState` + `useEffect` dans le même composant → hook custom dédié, dans `ui/hooks/` du domaine.

**Les trois états.** Tout composant asynchrone gère chargement, erreur et vide. Une liste vide muette n'est pas terminée.

**TypeScript.** `strict` toujours. Pas de `any` → `unknown` plus narrowing. Pas de `as` à la place d'un vrai typage. Pas de `@ts-ignore` sans commentaire d'au moins dix caractères. `interface` pour les objets publics, `type` pour les unions. Types d'API générés depuis le schéma OpenAPI, jamais écrits à la main. Types groupés en `namespace` par domaine.

**Erreurs.** Classes d'erreur custom avec message explicite, nommées `XxxError`, dans `common/exceptions/` du domaine. Exception : une API qui renvoie déjà des erreurs propres se relaie telle quelle. Jamais de message technique, étranger ou issu d'une 5xx exposé à l'utilisateur.

**Imports.** Alias `@/` obligatoire, jamais de `../../`. Named exports seulement, sauf pages et layouts Next.js. Import depuis l'`index.ts` public d'une feature, jamais ses sous-dossiers. Ordre : externes, internes absolus, relatifs locaux, types.

**CSS.** Mobile-first. Espacements depuis les tokens du design system, pas de `px` arbitraires. Pas de `!important` sauf surcharge documentée d'une lib tierce. `z-index` nommés. États interactifs présents. Tailwind : au-delà d'une liste de classes longue ou répétée, extraire un composant, ou `@apply` sous `@layer components` si c'est purement stylistique.

**Performance.** Composant image du framework, jamais `<img>` brut pour du contenu. `width`/`height` ou `fill` systématiques. `priority` sur le LCP, jamais lazy. Mémoïsation seulement si un problème est mesuré — une mémoïsation posée par réflexe est un constat.

**Propreté.** Zéro `console.log`, zéro import inutilisé, zéro code commenté, zéro lorem ipsum, zéro commentaire qui répète ce que le code dit déjà.

