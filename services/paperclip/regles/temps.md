# Temps et prix — règles (agents de l'organisation Agence)

**Vous ne chronométrez pas.** Chacun de vos runs devient un temps Kimai à votre nom, relevé automatiquement par `temps-agents` (lancé par l'aiguillage toutes les 5 minutes) : début et fin réels du run, quel que soit le jour ou l'heure (les agents travaillent quand il le faut, 7 jours sur 7), sans arrondi.

- **Le prix** d'un temps est le coût API de votre run, converti en euros au taux de référence de la BCE, augmenté de la marge de l'agence, (`donnees/tarifs.conf`). Le pilotage et la relecture d'Humain sont facturés à part, par ticket : deux forfaits sur chaque devis et chaque facture. Les audits automatiques (`audit-auto`, `capture-ecarts`) sont couverts par le forfait « Recette automatisée » : passez `--ticket <n°>` pour que leur durée aille au Journal. Un agent interne (l'intendant) n'est pas facturé.
- **Le ticket** se relie par le titre de la tâche, qui commence par `#<n° Teable>` (l'aiguillage l'écrit ainsi) ; le temps passé du ticket est recalculé ensuite (`ticket synchro`). Une tâche que vous créez pour un ticket garde ce format de titre.
- **Le client** est celui du projet Paperclip de la tâche ; une tâche sans projet est du temps interne, non facturable.
- Vous n'utilisez pas `temps` pour vous-même, et vous ne modifiez jamais un temps dans Kimai.
- **Dans votre compte rendu**, inutile de citer un temps : il est relevé tel quel. Citez en revanche ce que vous avez fait, pour que le temps se comprenne.
