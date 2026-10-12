# Préparation de Paperclip avant le démarrage, lue par install.sh : secret de session, données, et chemins montés
# qui doivent exister sur la machine (sinon Docker les crée en dossiers appartenant à root)
secrets paperclip BETTER_AUTH_SECRET:hex64
mkdir -p "$D" "$HOME/.config/agents" "$HOME/.config/"{kimai,teable,penpot,dolibarr} "$HOME/.config/controle-visuel" \
  "$HOME/.local/share/controle-visuel" "$HOME/.cache/ms-playwright" "$HOME/Applications" \
  "$HOME/Documents/dev/"{revisions,referentiels,installation} "$HOME/.claude/skills" "$HOME/.local/bin"
touch "$HOME/.config/installation/machine.conf" "$HOME/.claude/CLAUDE.md" "$HOME/.claude/RTK.md"
[ -f "$HOME/.config/memoire/memoire.mjs" ] || { mkdir -p "$HOME/.config/memoire"; touch "$HOME/.config/memoire/memoire.mjs"; }
