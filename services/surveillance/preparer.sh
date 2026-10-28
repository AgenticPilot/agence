# Préparation de la surveillance, lue par install.sh : configuration de Gatus (base.yaml : stockage, alertes ; outils.yaml :
# outils permanents installés, ceux qui ont un PORT et pas DEMANDE=oui). Alertes : ntfy de la machine (NTFY_SUJET de
# machine.conf), et canal Mattermost « alertes » de l'équipe agence (créé par l'aiguillage) s'il existe, posté par
# l'intendant pour que la mention @admin notifie.
mkdir -p "$D"/{config,data}
MM=http://127.0.0.1:8065/api/v4; mma=$(head -1 ~/.config/mattermost/jeton 2>/dev/null); canal=""
if [ -n "$mma" ] && [ -f ~/.config/agents/intendant/mattermost ]; then
  equipe=$(curl -fs -m 300 -H "Authorization: Bearer $mma" "$MM/teams/name/agence" | jq -r '.id // empty')
  [ -n "$equipe" ] && canal=$(curl -fs -H "Authorization: Bearer $mma" "$MM/teams/$equipe/channels/name/alertes" | jq -r '.id // empty')
fi
if [ -n "$canal" ]; then
  grep -q '^MM_JETON=' "$D/secrets.env" || echo "MM_JETON=$(head -1 ~/.config/agents/intendant/mattermost)" >> "$D/secrets.env"
  ALERTES="[{type: ntfy}, {type: custom}]"
else
  jaune "surveillance : canal Mattermost « alertes » introuvable (l'aiguillage le crée à sa première alerte), alertes par ntfy seulement."
  ALERTES="[{type: ntfy}]"
fi
{ printf 'storage:\n  type: sqlite\n  path: /data/data.db\nweb:\n  address: 127.0.0.1\n  port: %s\n' "$(conf surveillance PORT)"
  printf 'ui:\n  title: Surveillance de l’agence\n  header: Surveillance\n'
  printf 'alerting:\n  ntfy:\n    url: http://127.0.0.1:8092\n    topic: "%s"\n    priority: 4\n' "${NTFY_SUJET:-agence}"
  printf '    default-alert:\n      failure-threshold: 3\n      send-on-resolved: true\n      description: ne répond plus\n'
  [ -n "$canal" ] && printf '  custom:\n    url: %s/posts\n    method: POST\n    headers:\n      Content-Type: application/json\n      Authorization: "Bearer ${MM_JETON}"\n    body: %s\n    placeholders:\n      ALERT_TRIGGERED_OR_RESOLVED:\n        TRIGGERED: en panne\n        RESOLVED: rétabli\n    default-alert:\n      failure-threshold: 3\n      send-on-resolved: true\n      description: ne répond plus\n' \
    "$MM" "'{\"channel_id\": \"$canal\", \"message\": \"@admin **[ENDPOINT_GROUP] [ENDPOINT_NAME]** : [ALERT_TRIGGERED_OR_RESOLVED] ([RESULT_ERRORS])\"}'"
} > "$D/config/base.yaml"
{ echo "endpoints:"
  for o in "${TOUS[@]}"; do
    p=$(conf "$o" PORT); l=$(conf "$o" LIBELLE); [ -n "$p" ] && [ "$(conf "$o" DEMANDE)" != oui ] && [ -f "$DONNEES/$o/secrets.env" ] && [ "$o" != surveillance ] || continue
    printf '  - name: "%s"\n    group: Outils\n    url: http://127.0.0.1:%s/\n    interval: 1m\n    conditions: ["[STATUS] < 500"]\n    alerts: %s\n' \
      "$(conf "$o" PRODUIT)${l:+ ($l)}" "$p" "$ALERTES"
  done
} > "$D/config/outils.yaml"
echo "$ALERTES" > "$D/alertes"   # types d'alerte des sondes, relus par outils/preprod
