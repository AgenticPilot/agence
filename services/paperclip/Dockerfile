# Image officielle de Paperclip, plus les bibliothèques système de Chromium : sans elles, le Playwright des dépôts monté depuis
# ~/Applications ne lance aucun navigateur dans le conteneur (captures du contrôleur visuel et du graphiste, capture-ecarts).
# Les navigateurs eux-mêmes restent ceux de ~/.cache/ms-playwright, montés en lecture seule. PyYAML : devis lit .paperclip.yaml.
# Client Docker, Compose et make : les cibles des dépôts (QA, e2e, Lighthouse, hook de commit) passent par `docker compose run`,
# servies par le démon du service docker (compose.yaml), joint par la socket du volume partagé.
# pi : moteur des agents (adaptateur pi_local), à la version de l'adaptateur de cette image, sur le Colibri de la machine.
FROM docker:27.5.1-cli AS docker-cli

FROM ghcr.io/paperclipai/paperclip:sha-8f8a0ab
COPY --from=docker-cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker-cli /usr/local/libexec/docker/cli-plugins /usr/local/libexec/docker/cli-plugins
RUN ln -s /var/run/dind/docker.sock /var/run/docker.sock
# Jeton Forgejo de l'agent du run, fourni à git sans qu'il ait à le passer (git-jeton-agent)
COPY git-jeton-agent /usr/local/bin/git-jeton-agent
RUN git config --system credential.http://127.0.0.1:3030.helper /usr/local/bin/git-jeton-agent
RUN apt-get update \
 && apt-get install -y --no-install-recommends make libglib2.0-0t64 libnss3 libnspr4 libatk1.0-0t64 libatk-bridge2.0-0t64 \
      libcups2t64 libdrm2 libdbus-1-3 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 \
      libcairo2 libasound2t64 libatspi2.0-0t64 libx11-6 libxcb1 libxext6 fonts-liberation fonts-noto-color-emoji python3-yaml \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g @earendil-works/pi-coding-agent@0.74.0 && npm cache clean --force
