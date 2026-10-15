#!/usr/bin/env bash
# rendre.sh <source> <destination> : copie des fichiers texte de l'organisation (règles, consignes des agents) avec les
# gabarits remplacés par les valeurs de la machine ({{MAISON}}, {{MACHINE}}, {{GITHUB}}). Le dépôt reste anonyme, les agents
# lisent de vrais chemins absolus. Relais vers rendre_paquet du dépôt paperclip-commun (cloné à côté de ce dépôt).
set -euo pipefail
ICI=$(cd "$(dirname "$0")/../.." && pwd)
# shellcheck source=/dev/null
. "${PAPERCLIP_COMMUN:-$(dirname "$ICI")/paperclip-commun}/lib/paperclip.sh"
rendre_paquet "$1" "$2"
