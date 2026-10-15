# Image de vérification : bash, shellcheck, Node (memoire.mjs)
FROM node:22-alpine
RUN apk add --no-cache bash shellcheck make
WORKDIR /depot
COPY . .
CMD ["make", "lint"]
