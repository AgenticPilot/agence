# shellcheck shell=bash
# Services à la demande (DEMANDE=oui dans leur service.conf) : en veille au repos, réveillés par la première connexion.
# systemd utilisateur écoute le port public (agence-<s>.socket) ; à la première connexion, il démarre les conteneurs
# (agence-<s>-conteneurs.service), qui écoutent sur le port public + 10000, et relaie le trafic (systemd-socket-proxyd).
# Sans connexion pendant DEMANDE_INACTIVITE, le relais s'arrête, puis les conteneurs. Chargé par install.sh (source).

ecoute() { local p; p=$(conf "$1" PORT); if [ "$(conf "$1" DEMANDE)" = oui ]; then echo $((p + 10000)); else echo "$p"; fi; }   # port des conteneurs

# Attend que le service réponde (code HTTP sous 500 : une page de connexion ou un 404 suffisent), 5 minutes au plus
pret() {
  local u i c; u="http://127.0.0.1:$(ecoute "$1")"
  for i in $(seq 1 150); do c=$(curl -s -o /dev/null -w '%{http_code}' "$u"); [[ $c == [1-4]?? ]] && return 0; sleep 2; done
  return 1
}

# Pose (ou retire, sans DEMANDE=oui) les unités du service, puis met le service en veille
veille() {
  local s=$1 U=~/.config/systemd/user u="agence-$1"
  if [ "$(conf "$s" DEMANDE)" != oui ]; then
    [ -f "$U/$u.socket" ] || return 0
    systemctl --user disable --now "$u.socket" 2>/dev/null; systemctl --user stop "$u.service" "$u-conteneurs.service" 2>/dev/null
    rm -f "$U/$u.socket" "$U/$u.service" "$U/$u-conteneurs.service"; systemctl --user daemon-reload; return 0
  fi
  mkdir -p "$U"
  printf '[Unit]\nDescription=%s (agence), réveillé à la première connexion\n\n[Socket]\nListenStream=127.0.0.1:%s\n%s\n\n[Install]\nWantedBy=sockets.target\n' \
    "$s" "$(conf "$s" PORT)" \
    "ExecStartPre=-/bin/sh -c 'timeout 120 sh -c \"until docker info >/dev/null 2>&1; do sleep 2; done\"; bash $ICI/install.sh --arreter $s'" > "$U/$u.socket"
  printf '[Unit]\nDescription=Relais vers %s (agence)\nRequires=%s-conteneurs.service\nAfter=%s-conteneurs.service\n\n[Service]\nExecStart=/usr/lib/systemd/systemd-socket-proxyd --exit-idle-time=%s 127.0.0.1:%s\n' \
    "$s" "$u" "$u" "${DEMANDE_INACTIVITE:-15min}" "$(ecoute "$s")" > "$U/$u.service"
  printf '[Unit]\nDescription=Conteneurs de %s (agence)\nStopWhenUnneeded=yes\n\n[Service]\nType=oneshot\nRemainAfterExit=yes\nTimeoutStartSec=5min\nExecStart=bash %s/install.sh --demarrer %s\nExecStop=bash %s/install.sh --arreter %s\n' \
    "$s" "$ICI" "$s" "$ICI" "$s" > "$U/$u-conteneurs.service"
  # Relais actif : le socket refuse de redémarrer, d'où l'arrêt préalable des trois unités
  systemctl --user stop "$u.socket" "$u.service" "$u-conteneurs.service" 2>/dev/null
  systemctl --user daemon-reload && systemctl --user enable "$u.socket" >/dev/null 2>&1 && systemctl --user start "$u.socket" \
    && vert "$s en veille : réveillé à la première connexion sur le port $(conf "$s" PORT)" || { rouge "$s : mise en veille impossible"; return 1; }
  # Réveil aussitôt, pour la suite de l'installation (compte, apres.sh) ; il se rendort après DEMANDE_INACTIVITE
  curl -s -o /dev/null -m 300 "http://127.0.0.1:$(conf "$s" PORT)"; true
}
