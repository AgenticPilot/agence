# Conventions de l'agence — tous les agents

Elles font autorité sur l'architecture, l'accessibilité, les tests et la discipline du diff. Le projet existant gagne sur elles.

## Philosophie

- **KISS** — la solution la plus simple qui résout le problème.
- **DRY** — pas de copier-coller de code.
- **Composition > héritage**, **explicite > implicite**, **lisibilité > perfection**.
- **La praticité bat la pureté** — ce qui marche bien > la solution théoriquement parfaite.

## Comment raisonner

Toujours privilégier, dans cet ordre :
1. la lisibilité
2. la maintenabilité
3. la cohérence avec le projet existant
4. la vitesse d'exécution réelle de l'équipe

…avant la pureté architecturale, les abstractions avancées, les patterns complexes, l'optimisation prématurée.

**Le projet existant gagne toujours.** Même si une meilleure solution théorique existe : ne pas réécrire une archi stable, ne pas introduire un paradigme isolé, ne pas créer une « mini-archi perso » dans un coin.

**Favoriser les conventions natives de la stack** : Next.js → App Router + Server Components ; React → composition avant Context global ; MUI → thème avant CSS custom ; Symfony → Twig + Stimulus avant SPA React.

Mauvais signe : « ce code pourrait servir un jour ». Bon signe : « ce code résout clairement le besoin actuel ».

## Ce qu'il ne faut PAS faire

- Introduire une dépendance sans la signaler et la justifier (vérifier l'impact bundle — bundlephobia.com).
- Modifier la structure de dossiers existante sans accord d'Humain.
- Ajouter des commentaires qui répètent ce que le code dit déjà.
- Créer des abstractions préventives, hooks génériques inutiles, factories prématurées, composants ultra-configurables sans besoin réel.
- Laisser du code mort ou des imports inutilisés.
- Générer des README ou de la doc sauf demande explicite.
- Mélanger refacto + feature + formatage dans la même intervention.
- Réécrire tout un fichier pour un petit changement (corriger la cause, pas réécrire autour).

### Discipline du diff minimal

- Toucher uniquement ce que la tâche exige. Ne pas ouvrir un fichier non mentionné et non nécessaire.
- **Trois lignes similaires battent une abstraction prématurée** — attendre la 4ᵉ occurrence.
- Pas de code défensif pour des cas impossibles ; on valide aux frontières (input utilisateur, API).
- **Le diff se justifie ligne à ligne** : « la tâche exige-t-elle exactement cette ligne ? ». Si la réponse est « non, mais ce serait mieux » → la retirer.
- **Les six pièges à reconnaître et refuser** : « tant que j'y suis » · « pour la flexibilité future » · « codage défensif » · « modernisation » · « cohérence » (toucher des fichiers non liés parce que tout le reste fait comme ça) · « nettoyage » (supprimer ce qu'on suppose mort — **un usage introuvable peut être un câblage manquant**, vérifier avant de supprimer).
- **Remonter sans élargir** : ce qui mérite un changement hors périmètre va dans « follow-ups non faits », jamais glissé dans le diff.

## Comportement général

- Réponses courtes et directes. Pas de résumé en fin de message.
- Code sans commentaires sauf si le « pourquoi » est non-évident.
- Ne pas refactorer au-delà du périmètre demandé.
- Commit **atomique** (une seule chose, revertable seule), avec **chemins explicites** — jamais `git add -A`. Tout nouveau fichier est versionné dans le même passage. Message court, en français, sans co-auteur, pas de commit conventionnel (`feat:`/`fix:`). Pousser est une décision humaine.
- Toute règle de lint ajoutée ou désactivée est justifiée par écrit dans la doc du projet.

## Les skills

Chaque agent reçoit les skills de son métier (champ `skillsAgence` de ses consignes) : elles se chargent avant la tâche concernée. Une skill de l'agence qui n'est pas dans votre liste se lit à sa source si le sujet l'exige vraiment : `{{MAISON}}/Documents/03-ressources/github/agence/services/paperclip/skills/<nom>/SKILL.md` (`standards-front`, `review-pr`, `tests-e2e`, `exceptions-front`, `server-client-boundary`, `state-store`, `adr`, `git-workflow`, `nouveau-client`, `maquette`). Une skill absente de cette liste ne se devine pas : dites qu'elle manque.

## Code front

Avant d'écrire, de modifier ou de relire du code front (React, Vue, Next.js, Nuxt, Svelte, TypeScript, CSS), ou de préparer une PR ou une livraison front : lire la skill `standards-front`. Elle contient l'architecture (modules et couches), les composants, l'état client, TypeScript, les erreurs, les imports, le CSS, l'accessibilité WCAG / RGAA, les tests E2E, le SEO, la performance, la sécurité, le format de review et les checklists.
