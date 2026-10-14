---
name: exceptions-front
description: Gestion des erreurs côté front — arbre de décision pour choisir quelle erreur lever, non-exposition des messages techniques et 5xx, relais des messages métier exploitables, surfaces de remontée à l'utilisateur (formulaire, toast, dialog, rendu serveur), et pièges (fire-and-forget silencieux, message métier écrasé). À charger avant d'écrire un catch, de créer une classe d'erreur, ou quand un message technique en anglais remonte à l'utilisateur.
---

# Gestion des erreurs front

Objectif double : ne **jamais** exposer un message technique ou en langue étrangère à
l'utilisateur, mais remonter un message **métier** quand l'API en fournit un d'exploitable.

## Ce qui est exposable

| Contenu de la réponse d'erreur | Exposable ? |
|---|---|
| Description métier d'un **4xx volontaire** (409 conflit, 422 validation…) | ✅ |
| Titre générique (« An error occurred ») | ❌ |
| Champs techniques (`message`, `code`, ex. « Expired JWT Token ») | ❌ |
| Corps d'une **5xx** | ❌ — technique, souvent en anglais |

Un 4xx est une décision du back : il a un message pour l'utilisateur. Un 5xx est un incident : il
n'en a pas.

## Arbre de décision — quelle erreur lever

1. **401 sur un appel authentifié** → erreur de session dédiée. L'intercepteur HTTP gère la
   redirection vers l'authentification ; le catch local ne la refait pas.
2. **Cas métier connu et identifiable** (mauvais identifiants, ressource introuvable attendue) →
   **erreur dédiée** au cas, testée **avant** le fallback générique.
3. **4xx au message exploitable ET réellement affiché** (mutation derrière un formulaire ou un
   CTA) → erreur API qui **relaie la description métier**, avec un repli en langue du projet quand
   le champ métier est absent.
4. **Sinon** (lecture côté serveur qui finira en 404 ou en redirection, erreur avalée, aucune
   surface utilisateur) → **erreur générique**.

> Règle : l'erreur relayant le message API ne s'utilise **que** là où le message remonte
> réellement (toast, dialog, inline). Sur une lecture serveur qui finit en 404, elle n'apporte
> rien — garder l'erreur générique.

## Classes d'erreur

Une classe par cas métier significatif, étendant `Error`, nommée `XxxError`, placée dans le module
concerné : erreur métier dans `domain/`, échec de chargement dans `application/` (ou `infrastructure/`
quand le module n'a pas d'`application/`). Les erreurs transverses vivent dans `shared/`.

```ts
export class ProductNotFoundError extends Error {
  constructor(id: string) {
    super(`Produit introuvable : ${id}`)
    this.name = 'ProductNotFoundError'
  }
}
```

Chaque classe porte **a minima un message explicite**. Exposer aussi le code HTTP quand
l'appelant peut avoir besoin de brancher dessus.

**Exception à la règle** : si l'API renvoie déjà des erreurs propres et exploitables (message et
code structurés), les relayer directement plutôt que de les ré-emballer. Une couche de traduction
qui n'ajoute rien est du bruit.

## Pattern de référence

La traduction d'un statut HTTP en classe d'erreur vit dans `infrastructure/` du module, la couche
anti-corruption : seul endroit qui voit le client HTTP.

```ts
try {
    return await apiClient.post('…', data);
} catch (e) {
    // 401 : session expirée → l'intercepteur redirige.
    if (401 === (e as {status?: number})?.status) throw new UserNotLoggedError();
    // cas métier précis, testé AVANT le fallback
    if (404 === (e as {status?: number})?.status) throw new EmailNotFoundError();
    // 4xx métier → message API exploitable ; 5xx / inconnu → message générique
    throw new ApiError(e);
}
```

## Comment l'erreur remonte à l'utilisateur

| Surface | Mécanisme |
|---|---|
| Formulaire (mutation) | le hook de soumission catche → état d'erreur du formulaire **et** notification ; les violations 422 (`propertyPath`, `message`) sont relayées sous leur champ |
| Side-effect hors formulaire | `.catch` explicite + notification |
| Dialog dédié | la vue mappe le message dans son propre état d'erreur |
| Rendu serveur | `application/` renvoie une union (`{ status: 'not-found' }`), la couche de routage lève le 404 ; un échec de chargement remonte à la boundary d'erreur |
| 401 (transverse) | l'intercepteur HTTP redirige vers l'authentification |

Soumissions **anonymes** (formulaire public) : les envoyer sans en-tête d'authentification et les
marquer comme telles, pour qu'un token périmé en stockage local ne provoque pas une déconnexion
au submit. Les appels authentifiés gardent le comportement 401 → authentification.

## À éviter

- Relayer un **titre d'erreur générique** au lieu de la description métier — c'est le cas le plus
  fréquent, et il produit « Une erreur est survenue » là où l'API disait précisément quoi corriger.
- **Exposer un message de 5xx** : technique, souvent en anglais. Le neutraliser par un repli.
- **Fire-and-forget silencieux** (`void service.mutate()`) sur une action dont l'échec doit être
  visible → ajouter un `.catch` qui notifie.
- **Écraser un message métier utile** par une erreur générique sur une mutation surfacée.
- Un `catch` qui avale sans rien faire : soit l'erreur est traitée, soit elle remonte.
