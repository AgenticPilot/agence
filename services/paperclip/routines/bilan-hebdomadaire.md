---
{
 "titre": "Bilan hebdomadaire de l'agence",
 "agent": "intendant",
 "priorite": "low",
 "concurrence": "skip_if_active",
 "rattrapage": "enqueue_missed_with_cap",
 "declencheurs": [
  {
   "kind": "schedule",
   "cronExpression": "0 11 * * 1",
   "timezone": "Europe/Paris",
   "label": "Lundi 11h"
  },
  {
   "kind": "webhook",
   "label": "Déclenchement manuel"
  }
 ]
}
---

Bilan de la semaine écoulée : lancez `bilan-agence`, lisez-le, et rendez au plus trois recommandations selon vos consignes (section « Le bilan »). Vous ne modifiez rien.
