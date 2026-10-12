# Après chaque démarrage de Forgejo, lu par install.sh (variables DONNEES, GH, MIROIRS, COURRIEL) :
# compte « agence », miroirs des dépôts GitHub et modèles.
[ -n "${GH:-}" ] || { jaune "Forgejo : pas de GITHUB_COMPTE dans les réglages, ni miroirs ni modèles copiés."; return 0; }
COURRIEL="$COURRIEL" bash "$(dirname "${BASH_SOURCE[0]}")/miroirs.sh" "$DONNEES" "$GH" "${MIROIRS[@]}"
