---
name: standards-front
description: Standards front — architecture en modules et couches, composants, hooks, formulaires (react-hook-form + zod), état client, TypeScript strict, classes d'erreur, imports, CSS mobile-first, accessibilité WCAG 2.1 AA / RGAA, tests E2E, SEO, Core Web Vitals, sécurité, format de review PR, checklists avant PR et avant livraison. À charger AVANT d'écrire, modifier ou relire du code front (React, Vue, Next.js, Nuxt, Svelte, TypeScript, CSS, Tailwind, MUI), ou de préparer une PR ou une mise en production front.
---

# Standards front

Déplacé du `CLAUDE.md` global le 10/10/2026 pour ne plus être chargé dans chaque session (agents Paperclip, tâches sans code front). Contenu inchangé.
## Architecture front

**Portée : nouveaux projets uniquement.** Un projet existant garde son architecture, documentée ou constatée dans le code (par exemple `domains/` + `features/` + `core/`) : ne jamais y introduire `modules/`, `views/` ou `shared/`, ni mélanger les deux vocabulaires, même pour un nouveau dossier. Migrer un projet existant est une décision explicite, tracée en ADR ou dans un document de décisions accepté auquel le dépôt renvoie.

Un front est un seul contexte borné, consommateur d'une API. Il se découpe en **modules** par sous-domaine métier, et en **couches** à l'intérieur de chaque module (vocabulaire d'Evans et de Khononov).

### Quatre racines

- **La couche de routage** : un fichier par route, rien d'autre. **Aucune logique, aucun composant d'interface** : elle délègue à une vue de `views/` ou d'un module. Son emplacement dépend du framework, la règle porte sur **ce qu'elle contient, pas sur son nom**.
- **`views/`** : les pages qui composent plusieurs modules (accueil) et celles qui n'ont pas de métier (légal, erreurs, charte graphique). Aucune règle métier.
- **`modules/<module>/`** : un sous-domaine métier, c'est-à-dire un vocabulaire, des données et des règles propres. Un module ne suit pas l'arborescence des routes : une page peut en composer plusieurs, un module peut n'avoir aucune route.
- **`shared/`** : le socle sans métier. Kit d'interface et wrappers de libs, layout générique, SEO, thème, config du site, client HTTP et types générés de l'API, providers, outillage.

Critère de placement : un dossier qui a son propre vocabulaire et ses propres règles est un module. Une page sans règle va dans `views/`. Tout le reste va dans `shared/`.

### Couches d'un module
```
modules/[nom]/
  domain/           # types (namespace du module), value objects, règles pures. ZÉRO import framework
  application/      # cas d'utilisation : coordonne et décide (introuvable, redirection, bornes)
  infrastructure/   # accès aux données, traduction des données de l'API vers les types du domaine
  ui/               # composants, hooks ou composables, vue rendue par le routeur
  index.ts          # SEUL export public
```

- `application/` apparaît au **premier cas d'utilisation qui coordonne plusieurs appels ou prend une décision**. Avant, `ui/` appelle `infrastructure/` directement. On ne crée pas de dossier vide.
- Les value objects restent des **données immuables et des fonctions pures**, jamais des instances de classe : ils doivent traverser la frontière serveur / client et vivre dans un store.
- Le niveau de modélisation suit la complexité du sous-domaine : transaction script pour le support et le générique, value objects et service de domaine dès qu'une règle se répète, agrégat seulement s'il y a des invariants à protéger lors d'une modification.

### Règles de dépendance (vérifiées par un outil, avec un test qui les viole)
- Routage → `views/`, index public des modules, `shared/`.
- `views/` → index public des modules, `shared/`.
- **Un module n'importe jamais un autre module.** La composition se fait dans `views/`.
- `shared/` n'importe ni module, ni vue, ni routage. Le socle reçoit les données métier en propriétés.
- Dans un module : `domain/` → rien. `application/` → `domain/`, `infrastructure/`. `infrastructure/` → `domain/`, client HTTP du socle. `ui/` → `domain/`, `application/` (et `infrastructure/` seulement si le module n'a pas d'`application/`).
- Les types générés de l'API ne sont importés que par `infrastructure/` : c'est la couche anti-corruption. Ils ne sortent jamais du module sous leur forme brute.
- Chaque lib externe n'est importée que dans son wrapper.
- Une cible de QA écrit un import interdit, exige l'échec du lint, puis le retire.

### Frontière serveur / client
- Rendu serveur par défaut. La bascule client est **explicite** et se pose **sur la feuille**, jamais sur la branche — la remonter propage le client à tout le sous-arbre et masque la cause réelle.
- Ce qui traverse la frontière doit être **sérialisable** : ni fonction, ni instance de classe.
- Cache, mode de rendu, images et LCP → skill `server-client-boundary`.

---

## Décisions d'architecture (ADR)

Un choix structurant et coûteux à défaire se trace en ADR, dans les projets qui ont un dossier `doc/adr/`. C'est la **seule exception** à « ne pas générer de doc sauf demande explicite » : une ADR n'est pas de la doc spontanée, c'est le produit d'une décision réellement tranchée. On ne réécrit pas une ADR acceptée — on en crée une qui la remplace.

Convention, cycle de vie et template → skill `adr`.

---

## Composants

- **PascalCase** pour les composants, **camelCase** fonctions/variables, **SCREAMING_SNAKE_CASE** constantes.
- **Composants déclarés en constantes** (arrow function) plutôt qu'en `function` : `const Button = (props: ButtonProps) => { … }`. Aucun coût perf/mémoire vs une déclaration de fonction. Exception : les pages/layouts Next.js gardent leur `export default function` (convention du framework).
- Un composant = une responsabilité. > 150 lignes → découper.
- Props typées explicitement, jamais de `any`. `import type { ReactNode }` plutôt que `React.ReactNode`.
- Pas de logique métier dans les composants de présentation → hooks (React) / composables (Vue/Svelte).
- Les composants reçoivent leurs données en props, ils ne fetchent pas (sauf exceptions rares).
- Max **2 niveaux** de props drilling avant de chercher une solution (Context, hook, repenser l'archi).

### Centralisation de la logique dans des hooks
- **`useState` + `useEffect` dans le même composant → envisager un hook custom.** Dès qu'un composant combine état et effet, extraire la logique dans un `useXxx` dédié.
- La logique (état, effets, appels, dérivations) est centralisée dans des hooks ; le composant ne garde que le rendu et le câblage des props.
- Un hook = une responsabilité, nommé `useNomDuHook`, placé dans `ui/hooks/` du module concerné (ou `shared/ui/hooks/` s'il est réutilisable).

### Règle des 3 états (obligatoire sur tout composant async)
| État | Affichage |
|------|-----------|
| 🔄 Loading | Skeleton ou spinner adapté à la zone |
| ❌ Error | Message lisible + retry si pertinent |
| ∅ Empty | Message amical (jamais une liste vide muette) |

### Formulaires & validation
- Stratégie par défaut : **`react-hook-form` + `zod`** (via `@hookform/resolvers/zod`). Le schéma `zod` est la source unique de vérité : validation **et** type TS inféré (`z.infer`).
- Messages d'erreur explicites définis dans le schéma, affichés au champ et liés via `aria-describedby`. Validation `onBlur`/`onSubmit` (pas d'agressivité au keystroke).
- Le schéma de validation vit dans `domain/` du module ; le composant ne fait que câbler la lib de formulaire.

---

## État client

- **Un module = un store.** Actions nommées verbe + sujet, dérivations `select<Sujet>`.
- **État 100 % sérialisable** : aucune instance de classe stockée. Les valeurs dérivées sont calculées **à la lecture** par les fonctions pures du domaine, dans des dérivations mémoïsées, jamais par des instances de classe.
- Accès uniquement via les accesseurs typés du projet — jamais les primitives brutes de la lib, jamais une lecture directe de l'état dans un composant.
- Persistance (clé unique, liste blanche, attente de réhydratation) et pièges SSR → skill `state-store`.

---

## TypeScript

- `strict: true` toujours. Pas de `@ts-ignore` sans commentaire explicatif (≥ 10 car.).
- **Pas de `any`** → `unknown` + narrowing si le type est vraiment inconnu.
- Pas d'assertion `as` au lieu de typer correctement.
- `interface` pour les objets publics, `type` pour unions/intersections/utilitaires.
- Préférer les types union aux enums.
- Les types d'API sont **générés automatiquement depuis le schéma OpenAPI** (`openapi-typescript`, jamais édités à la main), consommés via un client typé (`openapi-fetch`), et importés **uniquement** par la couche `infrastructure/` des modules, qui les traduit vers les types du domaine. Aucun type d'API écrit ou dupliqué à la main.
- **Les types sont regroupés dans un `namespace` par module** (de façon générale), pour éviter les conflits et clarifier l'origine : `Catalog.Product`, `Catalog.ProductId`, `Blog.Article`…

---

## Gestion des erreurs

- Les erreurs sont traitées via des **classes d'erreur custom**, avec **a minima un message** explicite.
- Une classe par cas métier significatif, étendant `Error`, nommée `XxxError`, placée dans `domain/` du module pour une erreur métier, dans `application/` (ou `infrastructure/` sans couche application) pour un échec de chargement, dans `shared/` si elle est transverse.
- **Exception** : si l'API renvoie déjà des erreurs propres et exploitables (message + code structurés), les relayer directement plutôt que de les ré-emballer.
- **Ne jamais exposer à l'utilisateur un message technique, en langue étrangère, ou issu d'une 5xx.** Un 4xx volontaire porte un message métier exploitable, un 5xx est un incident et n'en a pas.
- Arbre de décision, surfaces de remontée et pièges (fire-and-forget silencieux, message métier écrasé) → skill `exceptions-front`.

```ts
export class ProductNotFoundError extends Error {
  constructor(id: string) {
    super(`Produit introuvable : ${id}`)
    this.name = 'ProductNotFoundError'
  }
}
```

---

## Imports

- Alias `@/` obligatoire — jamais de chemin relatif de plus d'un niveau (`../../`).
- Named exports uniquement (sauf pages/layouts Next.js).
- Import depuis l'`index.ts` public d'un module, jamais ses sous-dossiers.
- Ordre, un groupe par bloc séparé d'une ligne vide, trié automatiquement (`simple-import-sort` en erreur, corrigé par `eslint --fix`) :
  1. librairies tierces, framework compris (`react`, `next/*`, `vue`, `svelte`, `$app/*`, `@tanstack/*`) ;
  2. bibliothèque commune du projet (design system interne) ;
  3. socle (`shared/`) ;
  4. modules (`modules/`), et dans un module ses couches dans l'ordre `domain`, `application`, `infrastructure`, `ui` ;
  5. vues (`views/`) ;
  6. relatifs locaux (`./`, `../`) ;
  7. imports de types ;
  8. styles (`.css`) en dernier, leur ordre ayant un effet.
- Projet existant avec une autre convention d'ordre : on la garde, sauf décision explicite.

---

## CSS & styles

- Mobile-first : styles de base = mobile, `min-width` pour les breakpoints supérieurs.
- Espacements depuis les tokens du design system (MUI `spacing`, variables Tailwind/CSS) — pas de `px` arbitraires en dur.
- Tailles de police : **`px` par défaut pour le moment.** L'unité (`px` ou `rem`) est arbitrée à la création de chaque projet et notée dans le CLAUDE.md du projet — s'y tenir ensuite.
- Pas de `!important` sauf surcharge de lib tierce documentée.
- z-index = variables/constantes nommées, jamais de valeurs magiques.
- Pixel-perfect vs Figma sur tous les breakpoints. États interactifs présents (hover, focus, active, disabled).
- Animations conditionnées à `prefers-reduced-motion: no-preference`.
- **Tailwind — pas de listes de classes interminables.** Dès qu'une liste de classes devient longue ou se répète, extraire un **composant React** réutilisable. Si c'est purement stylistique (pas de logique), factoriser via `@apply` dans une classe sous `@layer components`. Ne pas empiler 20 utilitaires inline en doublon.


## Icônes

- **Un sprite SVG**, pas une police d'icônes : une police est lue comme du texte par les lecteurs d'écran, disparaît si elle ne charge pas, et reste monochrome.
- **Source : une bibliothèque open source**, **Lucide** par défaut (licence ISC, sans attribution), en dépendance de développement (`@iconify-json/lucide`). Jamais chargée à l'exécution, ni depuis le paquet ni depuis Iconify. Les icônes propres au design (logo, pictos sur mesure) vont dans `src/assets/icons/<nom>.svg` et rejoignent le même sprite.
- **La liste des icônes utilisées est versionnée** (`icons.json`). Un script versionné (`make icons`) lit la bibliothèque, assemble le sprite (`svgstore`) et génère le type union des noms d'icônes. `fill` et `stroke` en `currentColor`.
- **Le sprite généré est versionné** et servi en fichier statique. Un contrôle de la QA échoue si le sprite ou le type ne correspondent plus à la liste.
- **Un seul composant `Icon`** utilise le sprite (`<use href="/icons.svg#nom">`). Décorative : `aria-hidden="true"`. Porteuse de sens : `role="img"` et un nom accessible.
- Projet existant qui fait autrement (bibliothèque d'icônes, police) : on garde son approche, on ne migre pas en passant.
---

## Accessibilité — WCAG 2.1 AA (RGAA côté client français)

Référence : niveau AA, textes officiels du dossier des référentiels (`wcag-2.1/`, `rgaa-4.1.2/`), lus une section à la fois avec la commande `referentiel` (`referentiel wcag 1.4.3`, `referentiel rgaa 3.2`). Un critère AAA s'ajoute quand le besoin le justifie, cité par son numéro et son niveau.

### HTML sémantique
- Éléments natifs avant tout : `<button>` (actions), `<a href>` (navigation), `<nav>`, `<main>`, `<header>`, `<footer>`, `<article>`, `<section>`, `<aside>`. Ne jamais simuler un bouton avec un `<div>`.
- Un seul `<h1>` par page. Hiérarchie de titres stricte (pas de saut h2 → h4).
- Skip link en premier élément du `<body>`.

### Images
- `alt` obligatoire sur toute `<img>`. Vide (`alt=""`) si décorative.
- SVG inline : `aria-hidden="true"` si décoratif, sinon `role="img"` + `<title>`.

### Formulaires
- Chaque `<input>` a un `<label>` associé (`for`/`id` ou `aria-label`). Pas de placeholder comme seul label.
- Erreurs liées au champ via `aria-describedby`. `autocomplete` sur les champs standards.

### Clavier & focus
- Ordre de tabulation logique. Jamais `outline: none` sans `:focus-visible` contrasté de remplacement.
- Modale/drawer : focus trap + fermeture `Escape` + restauration du focus au déclencheur.
- Boutons icon-only : `aria-label` obligatoire. `aria-expanded`/`aria-controls`/`aria-haspopup` sur les composites.

### Couleurs & ARIA
- Contraste min 4.5:1 texte normal, 3:1 texte large / composants UI. Jamais l'info par la couleur seule.
- Rôles natifs avant rôles ARIA. `aria-live="polite"` pour les mises à jour dynamiques.
- Taille des cibles : pas d'exigence au niveau AA en WCAG 2.1. Quand c'est nécessaire (usage tactile dominant, public concerné, exigence client), appliquer le critère 2.5.5 (AAA) : 44×44 px CSS minimum, sauf équivalence, cible en ligne dans du texte, taille fixée par l'agent utilisateur ou présentation essentielle.

Audit statique du code et contraste (`contrast_checker.py`, `--suggest` pour corriger) → skill `a11y-audit` quand elle est installée ; sinon, critère par critère avec `referentiel`. Audit complet, clavier et lecteur d'écran → agent `Accessibility Auditor`.

---

## Tests E2E

Trois règles cardinales :
- **Ciblage exclusif par attribut de test dédié** (kebab-case, préfixé par le module), posé sur l'élément interactif lui-même. Jamais par texte, classe CSS ou `id`.
- **Jamais d'attente en dur** (`sleep`, `wait(3)`) — attente sémantique sur un texte, un élément ou une URL.
- **Rendu conditionnel testé en présence ET en absence** : deux scénarios distincts.

Un fichier par page ou par sujet, `<sujet>.e2e.ts`. Ne pas tester uniquement la page d'accueil.

Conventions complètes (nommage par catégorie, socle par page, couverture desktop/mobile, actions réutilisables, fixtures) → skill `tests-e2e`.

---

## SEO & balisage

- `<title>` unique 50-60 car., `<meta name="description">` unique 120-160 car., `<link rel="canonical">`, `hreflang` si multilingue.
- `<h1>` = sujet principal avec mot-clé. Texte d'ancre descriptif (pas « cliquez ici »).
- URLs lisibles avec mots-clés (`/nos-produits`, pas `/p?id=123`).
- JSON-LD pour `Organization`, `BreadcrumbList`, `Product`, `Article`, `FAQPage` — tester via Rich Results Test.
- Contenu important en SSR/SSG, pas en JS client seul. Sitemap XML + robots.txt cohérents.
- OpenGraph + Twitter Cards présents et valides.

---

## Performance — Core Web Vitals

| Métrique | Cible | Alerte |
|----------|-------|--------|
| LCP | < 2.5s | > 4s |
| CLS | < 0.1 | > 0.25 |
| INP | < 200ms | > 500ms |
| TTFB | < 800ms | > 1.8s |

- **Images** : WebP/AVIF prioritaire, toujours le composant image du framework — jamais `<img>` brut pour du contenu. `width`+`height` ou `fill` systématiques (anti-CLS). `loading="lazy"` hors viewport, `fetchpriority="high"`/`priority` sur le LCP (jamais lazy).
- **Fonts** : `font-display: swap` + préchargement des fontes critiques.
- **JS** : différer le non-critique (`defer`), code splitting par route, pas de tâche > 50ms sur le thread principal.
- **Mémoïsation** (`memo`/`useMemo`/`useCallback`) uniquement si un problème de perf est mesuré, jamais par réflexe.
- **Bundle** : tree-shaking vérifié, pas d'import d'une lib entière pour une fonction.
- Cible Lighthouse : Perf ≥ 90, A11y = 100, SEO = 100.

---

## Sécurité front

- Jamais de clé d'API exposée côté front — toujours côté backend.
- Sanitizer/valider tout input utilisateur. Pas d'`innerHTML` (préférer `textContent` ou le rendu framework). `DOMPurify` si HTML utilisateur inévitable.
- HTTPS partout, en-têtes de sécurité (CSP, X-Frame-Options).

---

## Format de review PR

Reviews concrètes, actionnables, pédagogiques, priorisées. Pas de remarque vague ni de débat de préférence personnelle. **Vérifier avant d'affirmer** : un usage introuvable peut être un câblage manquant, pas du code mort.

- **Bloquant** — bug, archi, perf majeure, accessibilité, sécurité, dette forte.
- **Suggestion** — non bloquant mais améliorable (ex. composant qui devient volumineux).
- **Nitpick** — micro-détail sans impact fonctionnel ; signaler sans bloquer.

> Une review ne doit pas transformer la PR en refacto géante. Corriger uniquement ce qui apporte une vraie valeur. Rien à signaler → le dire, ne pas fabriquer de findings.

Grille complète, dont l'accessibilité citée par **critère WCAG numéroté** → skill `review-pr`.

---

## Checklist avant PR (front)

- [ ] Pas de `console.log` (warn/error tolérés), pas de code commenté, pas de lorem ipsum
- [ ] Pas de `any` ni d'`as` injustifié
- [ ] Tous les `<img>` ont un `alt`, tous les `<input>` un label, boutons icon-only un `aria-label`
- [ ] Contraste vérifié sur tout nouveau composant UI
- [ ] `width`/`height` sur les nouvelles images (anti-CLS)
- [ ] Titres `<h1>`…`<h6>` hiérarchisés, focus visible sur l'interactif
- [ ] États loading / error / empty gérés
- [ ] Vérifié sur Chrome/Firefox/Safari aux breakpoints 375 / 768 / 1280px

---

## Checklist avant livraison (mise en prod)

Checklist complète (SEO, technique, QA, mails, légal, exploitation, sécurité, sauvegardes) →
skill `livraison`. Adapter aux ressources du projet, et **ne pas tester que la page d'accueil**.

Référence : checklist Opquast (checklists.opquast.com/fr/).
