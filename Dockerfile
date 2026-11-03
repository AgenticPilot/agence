# Image de travail : Node et Chromium de Playwright (même version que package.json), Python et Pillow
FROM mcr.microsoft.com/playwright:v1.64.1-resolute
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pil make \
  && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-fund --no-audit
COPY . .
# Chromium de l'image plutôt que le Chrome du système
ENV CHROME=""
ENTRYPOINT ["make"]
CMD ["help"]
