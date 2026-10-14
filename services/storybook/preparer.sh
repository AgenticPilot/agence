# Préparation de Storybook avant le démarrage, lue par install.sh : construit le Storybook statique de boilerplates-ui
# (dépôt public de GITHUB_COMPTE, étiquette VERSION de service.conf) dans $D/site, dans un conteneur Node jetable.
# Reconstruit seulement quand VERSION change ; sans GITHUB_COMPTE, rien n'est construit et la page reste vide.
version=$(conf storybook VERSION)
if [ -z "$GH" ]; then
  jaune "Storybook : GITHUB_COMPTE absent de agence.conf, Storybook non construit."
elif [ "$(cat "$D/site/.version" 2>/dev/null)" != "$version" ]; then
  t=$(mktemp -d)
  if git clone -q --depth 1 --branch "$version" "https://github.com/$GH/boilerplates-ui.git" "$t" \
    && sudo docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$t:/app" -w /app node:24.14.1-alpine \
         sh -c 'yarn install --frozen-lockfile --silent && yarn storybook:build >/dev/null'; then
    # Contenu remplacé dans le même dossier : nginx garde son montage, sans redémarrage
    mkdir -p "$D/site" && find "$D/site" -mindepth 1 -delete && cp -r "$t/apps/storybook/storybook-static/." "$D/site/" \
      && echo "$version" > "$D/site/.version"
    vert "Storybook : boilerplates-ui $version construit"
  else rouge "Storybook : construction de boilerplates-ui $version impossible"; fi
  rm -rf "$t"
fi
mkdir -p "$D/site"
