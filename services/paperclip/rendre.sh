#!/usr/bin/env bash
# rendre.sh <source> <destination> : copie des fichiers texte de l'organisation (règles, consignes des agents) avec les
# gabarits remplacés par les valeurs de la machine. Le dépôt reste anonyme, les agents lisent de vrais chemins absolus.
#   {{MAISON}}  dossier personnel réel du compte (AGENCE_MAISON, sinon celui de l'utilisateur)
#   {{MACHINE}} nom de la machine sur Tailscale (NOM_MACHINE de agence.conf ou machine.conf)
#   {{GITHUB}}  compte GitHub (GITHUB_COMPTE)
set -euo pipefail
SOURCE=$1; DEST=$2
MAISON=${AGENCE_MAISON:-$(getent passwd "$(id -un)" | cut -d: -f6)}
# shellcheck disable=SC1091
for conf in "$MAISON/.config/installation/machine.conf" "$MAISON/.config/agence/agence.conf"; do [ -f "$conf" ] && HOME=$MAISON . "$conf"; done
MACHINE=${NOM_MACHINE:-localhost}; GITHUB=${GITHUB_COMPTE:-}
[ -d "$SOURCE" ] || { echo "rendre.sh : $SOURCE introuvable" >&2; exit 1; }
mkdir -p "$DEST"
(cd "$SOURCE" && find . -type f) | while read -r f; do
  mkdir -p "$DEST/$(dirname "$f")"
  if grep -Iq . "$SOURCE/$f" 2>/dev/null; then
    sed -e "s#{{MAISON}}#$MAISON#g" -e "s#{{MACHINE}}#$MACHINE#g" -e "s#{{GITHUB}}#$GITHUB#g" "$SOURCE/$f" > "$DEST/$f"
  else cp "$SOURCE/$f" "$DEST/$f"; fi
done
