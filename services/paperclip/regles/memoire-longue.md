# Mémoire longue — règles d'écriture (agents de l'agence)

**Depuis le 06/10/2026, vous écrivez vous-même votre `MEMORY.md`**, et lui seul : le socle `commun/` et la mémoire d'un confrère vous sont fermés en écriture. `lire` et `chercher` vous rendent le socle commun (préfixé `[C]`) puis vos propres faits. Plafond 6 ko. Le journal, lui, reste commun à tous et n'a pas de limite.

Si votre fait en corrige un existant, corrigez-le : `remplacer <n> "<fait>"` — numéro sans préfixe, vos faits seulement. Un fait devenu faux se corrige ou s'oublie (`oublier <n>`), il ne s'empile pas.

## Où ranger quoi

- **Votre `MEMORY.md`** : un fait = une phrase vérifiable, datée si elle peut périmer, utile à votre métier à chaque réveil.
- **`{{MAISON}}/.config/memoire/pro/reference/<sujet>.md`** : savoir durable mais ponctuel (pièges d'API, infrastructure, recettes). Jamais chargé au réveil, trouvé par `chercher`.
- **Savoir propre à un dépôt client** : il ne va pas dans votre `MEMORY.md`, qui reste sans nom de client. Il va dans `{{MAISON}}/.config/memoire/pro/reference/depot-<dépôt>.md`, que vous lisez avant toute tâche sur ce dépôt et que vous complétez en section.
- **Enrichir avant de créer** : un savoir nouveau complète de préférence le document de référence existant sur le sujet. On n'en crée un nouveau que si le sous-point mérite son propre document, ou si le document existant atteint 10 ko.
- **Le journal** : relevés, raisonnement, détail d'un passage.
- **Le socle `commun/`** : seulement ce dont tous les agents ont besoin à chaque réveil. Aucun agent ne l'écrit, boss compris : un fait qui y aurait sa place se propose à Humain.
