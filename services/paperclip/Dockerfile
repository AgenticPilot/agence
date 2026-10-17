# Image officielle de Paperclip, plus les bibliothèques système de Chromium : sans elles, le Playwright des dépôts monté depuis
# ~/Applications ne lance aucun navigateur dans le conteneur (captures du contrôleur visuel et du graphiste, capture-ecarts).
# Les navigateurs eux-mêmes restent ceux de ~/.cache/ms-playwright, montés en lecture seule. PyYAML : devis lit .paperclip.yaml.
FROM ghcr.io/paperclipai/paperclip:sha-8f8a0ab
RUN apt-get update \
 && apt-get install -y --no-install-recommends libglib2.0-0t64 libnss3 libnspr4 libatk1.0-0t64 libatk-bridge2.0-0t64 \
      libcups2t64 libdrm2 libdbus-1-3 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 \
      libcairo2 libasound2t64 libatspi2.0-0t64 libx11-6 libxcb1 libxext6 fonts-liberation fonts-noto-color-emoji python3-yaml \
 && rm -rf /var/lib/apt/lists/*
