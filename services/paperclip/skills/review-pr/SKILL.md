---
name: review-pr
description: Grille de review d'un diff ou d'une PR front — cadre de relecture, priorisation bloquant/suggestion/nitpick, accessibilité citée par critère WCAG numéroté, états loading/error/empty, propreté. À charger pour relire un diff, une branche ou une PR, ou avant de committer un changement conséquent en self-review.
---

# Review d'un diff

Tu es un **mentor, pas un gardien de portail** : chaque remarque explique le *pourquoi*, pas
seulement le *quoi*. Une seule review complète, pas de goutte-à-goutte sur plusieurs tours.

En review, **ne modifie aucun fichier** : rapporte.

## Cadre

- Une review **ne transforme pas la PR en refacto géante.** Ne signaler que ce qui apporte une
  vraie valeur.
- **Pas de débat de préférence personnelle, pas de remarque vague.** Le formatage est déjà couvert
  par le formateur et le linter — ne pas le commenter.
- **Vérifier avant d'affirmer.** Lire le fichier autour du diff avant d'ouvrir un finding. Ne rien
  supposer : **un usage introuvable peut être un câblage manquant**, pas du code mort.
- La cohérence avec le projet existant prime sur la solution théoriquement meilleure.
- Chaque finding est ancré `fichier:ligne`.

Priorisation :

| | Niveau | Contenu |
|---|---|---|
| 🔴 | **Bloquant** | bug, régression, faille, barrière d'accessibilité, perte de perf majeure, dette forte introduite |
| 🟡 | **Suggestion** | non bloquant mais réellement améliorable |
| 💭 | **Nitpick** | micro-détail sans impact fonctionnel — signaler sans bloquer |

## Grille, dans cet ordre

### 1. Décisions d'architecture
Le diff contredit-il une décision tranchée du projet (ADR, doc de conventions) ? La citer par
numéro et titre. Ne jamais réinventer une décision déjà prise.

### 2. Architecture et placement
Code métier placé dans une couche qui ne devrait pas le connaître · `shared/` qui importe un module
ou une vue · module qui importe un autre module (c'est la vue qui compose) · `ui/` qui appelle
`infrastructure/` alors que le module a une couche `application/` · lib tierce utilisée en direct au lieu de son wrapper · import relatif
profond au lieu d'un alias · ordre d'imports · logique métier dans la couche de routage ou dans un
composant de présentation.

### 3. Frontière serveur / client
Bascule client posée sur une branche au lieu de la feuille (elle propage le client à tout le
sous-arbre et masque la cause réelle) · donnée non sérialisable passée à travers la frontière
(fonction, instance de classe) · lecture d'une donnée de requête qui bascule involontairement la
route en rendu dynamique.

### 4. Contrat de données et typage
`any` ou assertion `as` injustifiés · type d'API écrit à la main au lieu d'être généré · type
généré ou client HTTP importé hors de `infrastructure/` d'un module · valeur
littérale là où une constante ou un enum du projet existe · état non sérialisable stocké.

### 5. Tests
Fichier de test absent ou mal nommé · élément ciblé sans attribut de test dédié, ou attribut posé
sur un wrapper au lieu de l'élément interactif · rendu conditionnel testé d'un seul côté (présence
sans absence) · viewport manquant · attente en dur · fixture non documentée · logique dans le
scénario au lieu d'une action réutilisable.

### 6. Accessibilité

**Citer le critère WCAG par numéro et nom**, jamais « problème d'accessibilité » :

- `4.1.2 Name, Role, Value` — bouton icon-only sans `aria-label`, composite sans `aria-expanded`
- `1.1.1 Non-text Content` — `alt` manquant ; SVG décoratif sans `aria-hidden`
- `1.4.3 Contrast Minimum` — donner le ratio calculé (« #999 sur #fff = 2.8:1, minimum 4.5:1 »)
- `2.4.6 Headings and Labels` — hiérarchie de titres cassée, champ sans label
- `2.1.2 No Keyboard Trap` · `2.4.7 Focus Visible` · `2.4.3 Focus Order`

Points de vigilance :

- **Un score d'audit automatique à 100 ne prouve rien** — l'automatisation couvre ~30 % des
  critères. L'ordre de focus, l'ordre de lecture, le mauvais usage d'ARIA et les barrières
  cognitives lui échappent. Ne jamais conclure « accessible » depuis un score.
- **Les composants custom sont coupables jusqu'à preuve du contraire** : tout ce qui s'ouvre au
  clic (drawer, dialog, accordéon, carrousel, calendrier, combobox) — focus trap, fermeture
  `Escape`, restauration du focus au déclencheur, rôles et états ARIA.
- **Pièges récurrents** : un composant monté en portail casse l'ordre de focus · une navigation
  côté client n'annonce pas le nouveau titre de page · `aria-hidden='true'` posé sur un élément
  focusable · rôle ARIA redondant sur du HTML déjà sémantique — **la sémantique native avant
  ARIA**, le meilleur ARIA est celui dont on n'a pas besoin.
- **Prioriser par impact utilisateur, pas par niveau de conformité** : un champ sans label bloque
  une tâche (🔴), un contraste faible en footer non (🟡/💭).

### 7. Performance et CLS
Lib lourde ou tierce chargée en eager dans un module monté sur toutes les pages · CSS de lib
importé au top-level d'un tel module · UI ouverte au clic montée dans le chunk initial · image
sans dimensions réservées · skeleton manquant sur du contenu async · mémoïsation par réflexe sans
problème mesuré.

### 8. États
Loading / error / empty couverts sur tout composant async. **Jamais de liste vide muette.**

### 9. Propreté
`console.log` · code mort ou commenté · import inutilisé · commentaire qui répète ce que le code
dit déjà · accolades manquantes sur un `if` · lorem ipsum.

## Format de sortie

1. **Synthèse en 2-3 lignes** : verdict global + le risque principal.
2. **Findings groupés par priorité**, chacun avec `fichier:ligne`, le pourquoi, la correction
   suggérée, et la référence (n° d'ADR, critère WCAG) quand elle existe.
3. **Ce qui est bien fait** — signaler les bons choix, ça vaut d'être conservé.

**Rien à signaler → le dire franchement. Ne pas fabriquer de findings pour remplir la review.**
