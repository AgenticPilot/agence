# Préparation de Paperclip avant le démarrage, lue par install.sh : secret de session, données, et chemins montés
# qui doivent exister sur la machine (sinon Docker les crée en dossiers appartenant à root)
secrets paperclip BETTER_AUTH_SECRET:hex64
mkdir -p "$D" "$D/masque" "$HOME/Documents/dev/revisions/"{istqb,rgesn} "$HOME/.config/agents" "$HOME/.config/"{kimai,teable,penpot,dolibarr} "$HOME/.config/controle-visuel" "$HOME/.config/installation" \
  "$HOME/.local/share/controle-visuel" "$HOME/.cache/ms-playwright" "$HOME/Applications" \
  "$HOME/Documents/dev/"{revisions,referentiels,installation} "$HOME/.local/bin" \
  "$HOME/.claude/skills/"{standards-front,review-pr,tests-e2e,exceptions-front,server-client-boundary,state-store,adr,git-workflow}
touch "$HOME/.config/installation/machine.conf"
[ -f "$HOME/.config/memoire/memoire.mjs" ] || { mkdir -p "$HOME/.config/memoire"; touch "$HOME/.config/memoire/memoire.mjs"; }
