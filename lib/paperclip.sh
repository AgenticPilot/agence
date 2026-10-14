# shellcheck shell=bash
# Organisation Paperclip « Agence » : règles rendues pour cette machine, import de l'organisation, réglages de l'instance.
# Chargé par install.sh (source) : utilise ses variables (ICI, DONNEES, NOM, COURRIEL, SERVICES…).

# Règles de l'organisation, rendues avec les chemins et le nom de cette machine ; mémoire liée au dépôt
regles_paperclip() {
  local D=~/.config/paperclip/instructions/pro; [ -L "$D" ] && rm "$D"
  bash "$ICI/services/paperclip/rendre.sh" "$ICI/services/paperclip/regles" "$D"
  mkdir -p ~/.config/memoire
  [ -e ~/.config/memoire/pro ] || ln -s "$ICI/services/paperclip/memoire" ~/.config/memoire/pro
  vert "Règles rendues dans $D, mémoire liée au dépôt"
}

# 6. Organisation Paperclip « Agence », importée si absente dans le Paperclip de l'agence, agents en pause
#    (CLI paperclipai de la machine, pointée sur le service paperclip)
organisation_paperclip() {
  local api t id a
  api="http://127.0.0.1:$(conf paperclip PORT)"
  if ! command -v paperclipai >/dev/null; then
    jaune "Paperclip : CLI paperclipai absente, organisation à importer à la main depuis $ICI/services/paperclip (consignes rendues par rendre.sh)."
  elif attendre "$api/api/health"; then
    if paperclipai company list --api-base "$api" --json 2>/dev/null | jq -e 'any(.[]; .name == "Agence" and .status != "archived")' >/dev/null; then
      vert "Paperclip : organisation Agence déjà présente"
    else
      t=$(mktemp -d); bash "$ICI/services/paperclip/rendre.sh" "$ICI/services/paperclip" "$t"
      rm -rf "$t/compose.yaml" "$t/service.conf" "$t/preparer.sh" "$t/rendre.sh" "$t/regles" "$t/memoire" "$t/memoire.mjs"
      if paperclipai company import "$t" --api-base "$api" --target new --new-company-name Agence --include company,agents,projects --yes >/dev/null; then
        id=$(paperclipai company list --api-base "$api" --json | jq -r '.[] | select(.name == "Agence" and .status != "archived") | .id')
        for a in $(paperclipai agent list --api-base "$api" --company-id "$id" --json | jq -r '.[].id'); do paperclipai agent pause "$a" --api-base "$api" >/dev/null; done
        vert "Paperclip : organisation Agence importée, agents en pause"
      else rouge "Paperclip : import de l'organisation impossible"; fi
      rm -rf "$t"
    fi
    # Fonctions expérimentales de l'instance : discussion avec les agents, décisions, résumés, cartes d'état, espaces isolés
    curl -fs -X PATCH -H 'Content-Type: application/json' -o /dev/null "$api/api/instance/settings/experimental" \
      -d '{"enableAgentChat":true,"enableDecisions":true,"enableSummaries":true,"enableStatusCards":true,"enableIsolatedWorkspaces":true,"enableFirstTaskPlanProposal":true}' \
      && vert "Paperclip : discussion, décisions, résumés et cartes d'état activés" || rouge "Paperclip : fonctions expérimentales non activées"
    # Abonnement Claude : deux connexions dans le navigateur, possibles seulement depuis un terminal
    if [ -t 0 ]; then bash "$ICI/outils/connecter-claude"
    else jaune "Paperclip : lancer connecter-claude dans un terminal, sinon aucun agent ne tourne."; fi
  fi
}
