# Template d'ADR

À copier dans `doc/adr/NNNN-titre-en-kebab-case.md`.

```markdown
# NNNN — Titre court de la décision

- **Statut** : Proposée | Acceptée | Remplacée par ADR-NNNN | Abandonnée
- **Date** : AAAA-MM-JJ
- **Décideurs** : (qui a tranché)

## Contexte

Quel problème, quelle contrainte ou quel besoin a forcé un choix ? Décrire les forces en présence
(techniques, métier, équipe, délais) — factuel, au présent. Pas encore la solution.

## Décision

Ce qu'on décide, précisément. Formulation affirmative : « On utilise X », « On structure Y ainsi ».

## Alternatives envisagées

- **Option A** — pourquoi écartée.
- **Option B** — pourquoi écartée.

## Conséquences

- **Positives** : ce que ça apporte / simplifie / garantit.
- **Négatives / coûts** : ce que ça complique, verrouille, ou impose comme discipline.
- **Suivi** : ce qu'il faut surveiller, ce qui pourrait faire rouvrir la décision.
```

## Index

Chaque ADR ajoute une ligne à `doc/adr/README.md` :

```markdown
| [NNNN](NNNN-titre-en-kebab-case.md) | Titre court de la décision | Proposée |
```
