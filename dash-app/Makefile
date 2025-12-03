.PHONY: help install run clean test dev

help: ## Muestra ayuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Instala dependencias
	python3 -m pip install --upgrade pip
	pip install -r requirements.txt

run: ## Ejecuta la aplicación Dash
	python -m app.main

dev: ## Ejecuta en modo desarrollo con hot-reload
	DASH_DEBUG=True python -m app.main

clean: ## Limpia archivos temporales
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	find . -type d -name .pytest_cache -exec rm -rf {} +

test: ## Ejecuta tests
	pytest tests/ -v

lint: ## Ejecuta linter
	flake8 app/ --max-line-length=120

format: ## Formatea código con black
	black app/ tests/

# Comandos específicos de Dash
serve: run ## Alias de run

watch: dev ## Alias de dev (útil para quienes están acostumbrados a npm run watch)
