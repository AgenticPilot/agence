---
name: adr
description: Écrire une décision d'architecture (ADR) — convention de nommage, format Contexte/Décision/Alternatives/Conséquences/Statut, cycle de vie et règle d'immuabilité. À charger quand un choix structurant est tranché et doit être tracé, quand une décision existante doit être remplacée, ou pour initialiser un journal de décisions dans un projet qui n'en a pas.
---

# Architecture Decision Records (ADR)

Une décision = un fichier Markdown numéroté, versionné **à côté du code**. Le but : garder le
**pourquoi** d'un choix au même endroit que le code, daté et immuable — plutôt que dans une tête
ou un fil de discussion perdu.

Le template complet est dans [`reference.md`](./reference.md).

## Convention

- Emplacement : `doc/adr/` (ou `docs/adr/`, selon la convention du projet).
- Un fichier par décision : `NNNN-titre-en-kebab-case.md`, numéro à 4 chiffres, **incrémental et
  unique**. Vérifier le dernier numéro utilisé avant d'en attribuer un — deux ADR partageant un
  numéro cassent l'index et l'ordre de lecture.
- Format : Contexte · Décision · Alternatives envisagées · Conséquences · Statut.
- Statuts : `Proposée` · `Acceptée` · `Remplacée par ADR-NNNN` · `Abandonnée`.
- Une ligne dans l'index (`doc/adr/README.md`) à chaque ajout.
- Décisions communes à plusieurs dépôts, tranchées dans un document partagé (par exemple une
  proposition d'architecture acceptée, avec ses décisions numérotées) : chaque dépôt garde une ADR
  courte qui l'adopte, renvoie au document et cite les numéros de décision qu'il applique. On ne
  recopie pas le document.

## On ne réécrit pas une ADR acceptée

Si la décision change, on crée une **nouvelle** ADR qui remplace l'ancienne :

- sur l'ancienne : statut `Remplacée par ADR-NNNN` ;
- sur la nouvelle : `Remplace ADR-MMMM`, et le contexte explique ce qui a changé depuis.

L'historique du raisonnement reste ainsi lisible : on peut relire pourquoi le choix initial
était le bon à l'époque, ce qui évite de le reprendre par accident.

## Quand écrire une ADR

Une ADR se justifie quand la décision est **structurante et coûteuse à défaire** : elle contraint
le code futur, ou quelqu'un risque de la reprendre sans connaître les alternatives déjà écartées.

Typiquement : choix ou abandon d'une dépendance structurante · découpage de l'architecture ·
politique de cache ou de rendu · stratégie de state · taxonomie d'erreurs · conventions de
typage · stratégie de test · version figée d'un outil et sa raison.

À l'inverse, ce n'est **pas** de la documentation à produire spontanément : une ADR est le
produit d'une décision réellement tranchée, pas un exercice de rédaction. Un choix local et
réversible n'en mérite pas.

## Rédaction

- Le **contexte** est factuel, au présent, et décrit les forces en présence (techniques, métier,
  équipe, délais) — pas encore la solution.
- La **décision** est affirmative : « On utilise X », « On structure Y ainsi ».
- Les **alternatives** disent pourquoi elles ont été écartées. Une ADR sans alternative n'a pas
  arbitré grand-chose.
- Les **conséquences** incluent les coûts : ce que la décision complique, verrouille, ou impose
  comme discipline. Une ADR qui n'énonce que des bénéfices est incomplète.
- Le **suivi** dit ce qui pourrait rouvrir la décision.

Statut à la création : `Proposée`. C'est l'humain qui accepte.
