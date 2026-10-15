# Fonctions Paperclip communes. `make` ou `make help` liste les commandes.
.DEFAULT_GOAL := help
.PHONY: help lint typecheck docker-build docker-lint clean

help: ## Liste les commandes
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-12s %s\n", $$1, $$2}'

lint: ## Vérifie la syntaxe bash, JavaScript, et shellcheck s'il est installé
	bash -n lib/paperclip.sh connecter-claude
	node --check memoire.mjs
	@if command -v shellcheck >/dev/null; then shellcheck -x lib/paperclip.sh connecter-claude; else echo "shellcheck absent : make docker-lint"; fi
	@echo "Syntaxe correcte"

typecheck: lint ## Pas de typage statique (bash, JavaScript sans types) : vérifie la syntaxe

docker-build: ## Construit l'image de vérification (shellcheck, Node)
	docker compose build

docker-lint: ## Vérifie dans le conteneur, shellcheck compris
	docker compose run --rm verifier

clean: ## Rien à nettoyer : aucun fichier produit
	@true
