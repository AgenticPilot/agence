# Maquettes Penpot des sites de démonstration. `make` ou `make help` liste les commandes.
SITES := rrc circuit_center batagora repamoto phl mid portfolio oraki cosidam radio_tuira quai_des_jantes jantes_gommes wering
SITE ?= rrc
PYTHON ?= python3
CHROME ?= $(firstword $(wildcard /usr/bin/google-chrome /usr/bin/chromium))
export CHROME

.DEFAULT_GOAL := help
.PHONY: help install dev apercu penpot bibliotheque synchroniser build sauvegarder start lint typecheck clean docker-build docker-run docker-shell

help: ## Liste les commandes
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-14s %s\n", $$1, $$2}'
	@echo "  Sites : $(SITES) (SITE=rrc par défaut)"

install: ## Installe Playwright et les icônes Lucide (Pillow vient du système : python3-pil)
	npm ci --no-fund --no-audit
	@$(PYTHON) -c "import PIL" || echo "Pillow manquant : sudo apt install python3-pil"

dev: apercu ## Alias de apercu

apercu: ## Aperçu HTML et captures d'un site dans rendus/SITE (SITE=…)
	$(PYTHON) generer.py $(SITE)

penpot: ## Pousse un site dans Penpot et capture son rendu réel (SITE=…)
	$(PYTHON) generer.py $(SITE) --penpot

bibliotheque: ## Met à jour la bibliothèque Penpot en place (composants changés dans le code ; FORCER=1 écrase les retouches)
	$(PYTHON) bibliotheque.py $(if $(FORCER),--forcer)

synchroniser: ## Accepte « Mettre à jour » dans chaque maquette dont un composant de la bibliothèque a changé
	$(PYTHON) synchroniser.py

build: ## Pousse les sites de l'agence dans Penpot (pas le portfolio) puis exporte les fichiers .penpot
	@for s in $(filter-out portfolio,$(SITES)); do echo "== $$s"; $(PYTHON) generer.py $$s --penpot || exit 1; done
	$(MAKE) sauvegarder

sauvegarder: ## Exporte chaque fichier Penpot du projet dans penpot/ (versionné)
	$(PYTHON) sauvegarder.py

start: ## Affiche l'adresse de Penpot
	@echo "$${PENPOT_URL:-http://127.0.0.1:9001}  (équipe agence, projet « Sites clients »)"

lint: ## Vérifie la syntaxe Python et JavaScript
	$(PYTHON) -m py_compile *.py sites/*.py
	@for f in *.cjs; do node --check $$f || exit 1; done
	@echo "Syntaxe correcte"

typecheck: lint ## Pas de typage statique ici (Python sans annotations) : vérifie la syntaxe

clean: ## Supprime les rendus, le cache des mesures de texte et les caches Python
	rm -rf rendus mesures.json __pycache__ sites/__pycache__

docker-build: ## Construit l'image (Playwright, Chromium, Python, Pillow)
	docker compose build

docker-run: ## Lance une commande make dans le conteneur (CMD="penpot SITE=phl")
	docker compose run --rm maquettes $(CMD)

docker-shell: ## Ouvre un shell dans le conteneur
	docker compose run --rm --entrypoint bash maquettes
