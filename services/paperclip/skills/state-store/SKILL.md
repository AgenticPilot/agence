---
name: state-store
description: État client partagé — un store par domaine, état 100 % sérialisable avec domain models reconstruits à la lecture, accès typé obligatoire, persistance (clé unique, liste blanche, attente de réhydratation), store source de vérité contre contexte de câblage, et pièges SSR (instance par requête, réhydratation manuelle, mismatch d'hydratation). À charger avant d'ajouter un store ou un état persisté, quand une garde statue à tort sur un état vide, ou devant un mismatch d'hydratation.
---

# État client partagé

Vaut pour Redux Toolkit, Pinia, Zustand, les stores Svelte. Les exemples citent une lib pour être
lisibles ; la règle est dans le texte.

## Un domaine = un store

Chaque domaine qui a besoin d'état client expose **un** store, dans son propre dossier
(`domains/<domaine>/.../store/`). Les stores sont assemblés en un point unique.

Un store expose ses **actions** et son état. Les **types de l'état** vivent à côté, avec l'état
initial.

Nommage : actions **verbe + sujet** (`setUser`, `setCartItems`, `reset`) · dérivations
`select<Sujet>`.

## Règle d'or : état 100 % sérialisable

**Le store ne contient que des données brutes sérialisables. Aucune instance de classe dans
l'état.** Les domain models (classes avec getters et méthodes) sont **reconstruits à la lecture**
par des **dérivations mémoïsées**, jamais stockés.

```ts
// Redux Toolkit
state.user.user                      // RawUser | undefined — brut
export const selectUser = createSelector(
    (s: RootState) => s.user.user,
    raw => (raw ? new User(raw) : null)
);
```

```ts
// Pinia — même principe, la dérivation est un getter
getters: {
    user: state => (state.raw ? new User(state.raw) : null),
}
```

Pourquoi : un état sérialisable se persiste sans transformation fragile, passe les contrôles de
sérialisabilité de la lib, et reste prévisible — **pas de getters perdus à la réhydratation**.

Variante acceptable : garder les données brutes et exposer les dérivations (prix, lien, remise)
comme **fonctions pures** du domaine, plutôt qu'une classe reconstruite.

## Accès typé obligatoire

Toujours passer par les accesseurs typés du projet. **Jamais** les primitives brutes de la lib,
**jamais** une lecture directe de l'état dans un composant.

Hors composant (dans un service), lire via les dérivations, pas en fouillant l'état.

## Persistance

- **Une clé unique par domaine**, préfixée par le projet (`monapp.user`, `monapp.cart`).
- Le stockage vient **toujours** d'un module dédié **SSR-safe**, jamais d'un import direct du
  stockage web. Raison : le module de store est souvent exécuté au rendu serveur, où le stockage
  web n'existe pas — le module dédié renvoie un noop côté serveur et le vrai stockage côté
  navigateur.
- **Liste blanche explicite** des champs persistés. Ne jamais persister l'état entier par défaut.
- Durée de vie choisie selon le besoin : stockage persistant pour un panier ou une session,
  stockage de session pour un tunnel.
- **Toute garde ou tout effet qui lit un état persisté et pourrait statuer à tort sur l'état
  initial vide attend la réhydratation.** Gardes d'étape et redirections « données absentes » sont
  les cas typiques : sans cette attente, elles se déclenchent au premier rendu et cassent le
  parcours de façon intermittente.

## Store = source de vérité, contexte = câblage

Quand un parcours détient son état dans un store persisté, **aucun contexte ne redéclare ses
valeurs métier**. Un contexte de parcours ne porte que le **non-sérialisable** : instances de
formulaire partagées entre étapes, refs, orchestration.

L'affichage (résumé, récapitulatif) lit par les **dérivations du store**, pas par le contexte :
garde et récap lisent ainsi la même donnée committée, sans double source de vérité.

Les formulaires sont **hydratés depuis le store** au montage : valeurs par défaut = valeurs
persistées, reset one-shot gaté sur la réhydratation, persistance au fil de la saisie gardée elle
aussi sur la réhydratation.

## Pièges SSR

### 1. Instance neuve par requête serveur, singleton navigateur

Ne **jamais** exporter puis consommer un store singleton de module côté serveur : l'état fuirait
d'une requête à l'autre. La fabrique renvoie une **instance neuve par appel serveur** et un
**singleton au navigateur** (l'état survit aux navigations client).

Ne pas remplacer par une ref de composant : le provider est souvent remonté à chaque route, le
store serait recréé à chaque navigation.

### 2. Réhydratation manuelle après montage

Réhydrater automatiquement crée une course : le HTML serveur part de l'état initial, le premier
rendu client parfois de l'état persisté → mismatch intermittent. Déclencher la réhydratation
**explicitement dans un effet, après montage**, pour que le rendu serveur et le premier rendu
client partent tous deux de l'état initial. Toute logique qui dépend de l'état réhydraté attend
le signal de fin de réhydratation.

Corollaire : ne pas bloquer le rendu en attendant la réhydratation — cela sacrifie le contenu
rendu côté serveur.

### 3. UI dépendant d'un état que le serveur ne connaît pas

Un composant rendu côté serveur dont l'affichage dépend d'un état **inconnu du serveur**
(authentification par token, état persisté) **doit** gâter cet affichage sur un « monté ? » :
faux au rendu serveur **et** au premier rendu client, vrai après montage. Sinon → mismatch
d'hydratation.

Exemple : un CTA de compte rend « Se connecter » tant que non monté (identique au serveur), puis
bascule sur « Mon compte ». Le flicker d'une frame est inhérent à une authentification côté
client et s'assume.
