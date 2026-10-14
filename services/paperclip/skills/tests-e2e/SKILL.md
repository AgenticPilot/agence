---
name: tests-e2e
description: Conventions de tests end-to-end — un fichier par page ou par sujet, ciblage exclusif par attribut de test, attentes sémantiques au lieu d'attentes en dur, rendu conditionnel testé en présence ET en absence, couverture desktop et mobile, scénarios minces avec actions réutilisables, fixtures documentées. À charger avant d'écrire ou de corriger un test e2e, et quand une suite e2e est instable ou passe au vert sans rien vérifier.
---

# Tests end-to-end

Agnostique du runner (Playwright, Cypress, CodeceptJS, Selenium). Les règles portent sur ce que
le test garantit, pas sur l'outil.

## Un fichier par page ou par sujet

Toute nouvelle page ou tout nouveau module a son fichier de test, `<sujet>.e2e.ts`, nommé d'après
**ce qu'il couvre**, sans suffixe de catégorie :

| Couvre | Exemples |
|---|---|
| une page ou un module | `accueil.e2e.ts`, `contact.e2e.ts`, `catalogue.e2e.ts`, `legal.e2e.ts` |
| un parcours multi-étapes | nommé d'après le parcours, `commande.e2e.ts` |
| un sujet transverse | `header.e2e.ts`, `navigation.e2e.ts`, `breadcrumb.e2e.ts`, `seo.e2e.ts` |

**Ne pas tester uniquement la page d'accueil.** Une suite qui ne couvre que la home donne une
fausse impression de couverture.

## Socle par page, puis au-dessus du socle

Le socle minimal, sur chaque page : statut 200 · un seul `<h1>` · title et meta description
présents et non vides · l'événement d'analytics de page si le projet en a.

Au-dessus du socle : les CTA principaux · les formulaires (soumission valide **et** soumission en
erreur) · les états conditionnels · l'affichage selon rôle ou permission quand il y en a.

## Ciblage : attribut de test exclusivement

- **Tout élément ciblé porte un attribut de test dédié.** L'ajouter dans le composant s'il manque.
- Nommage : `kebab-case`, **préfixé par le module** (`contact-form-submit`, `catalog-card-price`).
- **Jamais de ciblage par texte, classe CSS, ou `id`.** Le texte change à la première relecture
  éditoriale, la classe au premier refacto de style, l'`id` peut être dupliqué ou généré.
- L'attribut se pose sur **l'élément interactif lui-même** (le bouton, le lien, le champ), pas sur
  un wrapper — sinon le clic part sur le conteneur et le test passe sans rien actionner.

## Jamais d'attente en dur

`wait(3)` / `sleep` sont interdits : trop courts ils rendent la suite instable, trop longs ils la
rendent lente, et dans les deux cas ils masquent la cause réelle. Remplacer par une attente
**sémantique** :

| Besoin | Attente |
|---|---|
| Un texte doit apparaître | attente sur le texte, timeout généreux, message d'erreur descriptif |
| Un élément doit être visible | attente sur son attribut de test |
| Une redirection doit aboutir | attente sur l'URL, avec retries |
| Un élément doit disparaître | attente d'invisibilité, échec explicite s'il reste visible |

**Jamais de vérification DOM instantanée sur un élément monté en différé** (script tiers chargé à
l'idle, contenu hydraté après le premier rendu) : attente explicite obligatoire.

## Rendu conditionnel : présence ET absence

Quand un élément est rendu conditionnellement, **deux scénarios distincts** :

- un avec la donnée qui active la condition → l'élément est visible ;
- un avec la donnée qui ne l'active pas → l'élément est **absent**.

Ne tester que la présence laisse passer le cas où l'élément s'affiche toujours.

## Couverture viewport

Chaque page a un scénario desktop **et** un scénario mobile. Les éléments cachés par breakpoint
sont testés dans le viewport où ils sont visibles — un élément masqué en CSS reste dans le DOM et
peut faire passer un test à tort.

## Scénarios minces, actions réutilisables

Les scénarios décrivent **l'intention** ; toute la mécanique (sélecteurs, attentes, boucles,
messages d'erreur) vit dans des **actions typées** réutilisables.

- Une action qui attend un élément enveloppe son attente dans un try/catch, avec un message
  précisant le sélecteur, le timeout et une piste de debug. Un échec e2e sans message utile coûte
  plus cher que le test n'en rapporte.
- **Jamais de littéral quand une constante du projet existe** : les actions importent les enums et
  constantes de l'application (routes, valeurs de formulaire, libellés). Un test qui recopie une
  valeur en dur ne détecte pas son changement.
- Réutiliser une action existante plutôt que d'en réimplémenter une variante.

## Fixtures

Toute fixture est documentée : son identifiant, l'URL publique où elle est visible, et **les
conditions qu'elle active ou désactive**. Sans ça, personne ne sait quelle fixture choisir pour
tester la branche « absence » d'un rendu conditionnel.

## Le piège du vert qui ne prouve rien

Une suite qui tourne contre un build antérieur au diff passe au vert **sans avoir exécuté le
code testé**. Avant de conclure qu'une suite valide un changement, vérifier que l'artefact testé
contient bien ce changement — build forcé, ou commit intermédiaire. Un vert obtenu sur du code
absent est pire qu'un rouge.
