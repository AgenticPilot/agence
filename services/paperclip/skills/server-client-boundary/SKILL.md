---
name: server-client-boundary
description: Frontière serveur/client et politique de cache dans un framework à rendu hybride — la couche de routage délègue à une vue, rendu serveur par défaut, bascule client posée sur la feuille, données sérialisables à la traversée, cache et mode de rendu décidés explicitement, lecture d'une donnée de requête qui bascule la route en dynamique, images et LCP. À charger quand un composant casse au rendu serveur, quand une route devient dynamique sans raison apparente, quand du cache ne prend pas, ou avant de placer une bascule client.
---

# Frontière serveur / client

Vaut pour tout framework à rendu hybride : React Server Components (Next App Router), îlots
Nuxt/Astro, `+page.server` de SvelteKit, ou du rendu serveur classique hydraté par des
composants isolés (Symfony + Stimulus). Les exemples donnent **deux** instanciations ; la règle
est dans le texte, pas dans l'exemple.

## La couche de routage ne contient rien

Un fichier par route, rien d'autre. **Aucune logique, aucun composant UI.** Chaque route délègue
immédiatement à une **vue** : celle de `views/` (page qui compose plusieurs modules ou sans métier), ou
celle d'un module, importée par son `index` public. Le routage n'importe que `views/`, l'`index` public
des modules et `shared/`.

```
Next App Router     app/contact/page.tsx        →  <ContactView />   de @/modules/contact
Nuxt                pages/contact.vue           →  <ContactView />   de ~/modules/contact
```

En SvelteKit, le code serveur d'un module s'exporte par son `index.server.ts`, importé par les
fichiers `*.server.ts` du routage.

Bénéfice : la vue est testable et déplaçable sans toucher au routeur, et une migration de routeur
ne réécrit pas l'application.

## Rendu serveur par défaut

**La bascule client est explicite et se justifie.** Elle est nécessaire quand le composant a
besoin d'état local, d'un effet, du DOM, d'événements navigateur, ou d'un contexte client — **et
qu'un composant serveur l'importe.** Ce second membre compte autant que le premier.

### La bascule marque une frontière, pas une nature

Elle ne décrit pas le composant : elle déclare **l'endroit où le rendu franchit la frontière**.
Tout ce qui vit en dessous est déjà client et n'a pas à la répéter.

**Poser la bascule sur la feuille, jamais sur la branche.** La remonter propage le client à tout
le sous-arbre, gonfle le bundle, et surtout **masque la cause réelle** : la casse vient soit d'un
hook, soit d'une prop-fonction (callback de thème, render-prop). Corriger sur la feuille.

### Ce qui traverse doit être sérialisable

Un module porteur de la bascule doit rester **appelable depuis le serveur** : ses props
*obligatoires* sont sérialisables. Ni fonction (`onClick`, `getHref`), ni instance de classe, ni
`Map`/`Set`/`Date` selon le framework — seulement des objets bruts.

```tsx
// ✓ frontière réelle : props brutes, les dérivations passent par les fonctions pures de domain/
'use client';
export const DealerView = ({dealer}: {dealer: Dealer}) => … dealerHref(dealer) …

// ⚠️ annonce une porte d'entrée que ses props rendent inatteignable
'use client';
export const DealerView = ({onSelect}: {onSelect: (id: string) => void}) => …
```

```vue
<!-- Nuxt : même contrainte — ce qui passe par le payload SSR doit être sérialisable -->
<script setup>const props = defineProps({rawDealer: Object})</script>
```

Rien ne l'empêche automatiquement — ni lint, ni typage, ni test. Une bascule « en trop » est un
no-op, et elle a même un intérêt : elle rend lisible au `grep` ce qui appartient au graphe client.
Le point à retenir est de **savoir ce qu'on déclare**, pas de traquer les bascules excédentaires.

## Politique de cache

**Rien n'est caché par défaut** dans les frameworks récents. Deux mécanismes indépendants, à
décider **explicitement et séparément** :

1. **Le cache de données** — par requête sortante : durée de revalidation, tags d'invalidation.
2. **Le mode de rendu de la route** — statique, régénéré, ou dynamique.

Le piège principal : **lire une donnée de requête force le rendu dynamique**, quelle que soit la
durée de revalidation déclarée sur le segment. Cela vaut pour les paramètres d'URL, les cookies et
les en-têtes — **y compris lus depuis la génération des métadonnées**, ce qui bascule la route
entière sans que rien ne le signale.

Corollaires :

- Lire un en-tête dans une frontière **globale** (layout racine, page 404) bascule **tout le site**
  en dynamique et fait perdre le rendu statique. Ne jamais y toucher aux en-têtes.
- Une donnée par-URL peut souvent être résolue **côté client** plutôt qu'en lisant un en-tête
  côté serveur — c'est ce qui préserve le rendu statique.
- Quand la même donnée est nécessaire au rendu **et** aux métadonnées, la dédupliquer par le
  mécanisme de cache par requête du framework plutôt que de la fetcher deux fois.
- Vérifier le mode de rendu obtenu dans la sortie de build, pas dans l'intention : c'est la seule
  source fiable.

## Images

- Jamais de balise brute pour du contenu : passer par le composant image du framework, qui gère
  formats modernes, tailles et lazy.
- **Dimensions réservées systématiquement** (`width`+`height`, ou un conteneur au ratio contraint)
  — c'est la première cause de CLS.
- **Priorité haute sur l'image du LCP, et jamais de lazy dessus.** Lazy sur le LCP est une
  régression de perf garantie.
- Hors viewport : lazy.
- Tout hôte distant doit être déclaré dans la configuration du framework.
