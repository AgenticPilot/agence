# Après chaque démarrage de code-server, lu par install.sh : extensions en version figée, depuis Open VSX. Continue (assistant
# de code) et le pack de langue française (interface en français par --locale fr du compose.yaml ; les textes plus récents que le pack restent en anglais)
for e in Continue.continue@2.1.0 MS-CEINTL.vscode-language-pack-fr@1.131.0; do
  compose code-server exec -T code-server code-server --list-extensions 2>/dev/null | grep -qix "${e%@*}" \
    || { compose code-server exec -T code-server code-server --install-extension "$e" >/dev/null 2>&1 \
         && vert "code-server : extension ${e%@*} installée" || rouge "code-server : extension ${e%@*} non installée"; }
done
