.DEFAULT_GOAL := help

.PHONY: help install-all install-backend install-frontend install-dash update-frontend dev dev-backend dev-frontend dev-dash db-init db-seed db-clean db-reset test test-backend test-frontend docker-build docker-up docker-down docker-logs lint format clean

help:
	@echo "Mining Analytics Platform - Comandos Disponibles"
	@echo "------------------------------------------------"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'


# Instalación
install-all: install-backend install-frontend install-dash ## Instala dependencias de todos los módulos

update-frontend: ## Actualiza dependencias del frontend
	cd frontend && $(MAKE) update

install-backend:
	cd backend && $(MAKE) install

install-frontend:
	cd frontend && $(MAKE) install

install-dash:
	cd dash-app && $(MAKE) install

# Desarrollo (Todo en uno)
dev: ## Levanta todo el entorno con Docker (Backend, Frontend, Dash, DB)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up --build

# Desarrollo (Servicios individuales - Ejecutar en terminales separadas)
dev-db: ## Levanta solo la base de datos (Docker)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up db

dev-backend-docker: ## Levanta solo el backend (Docker)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up backend

dev-frontend-docker: ## Levanta solo el frontend (Docker)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up frontend

dev-dash-docker: ## Levanta solo la app Dash (Docker)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up dash

# Desarrollo Local (Sin Docker - Requiere DB corriendo)
dev-backend-local: ## Ejecuta el backend localmente (sin Docker)
	cd backend && $(MAKE) run

dev-frontend-local: ## Ejecuta el frontend localmente (sin Docker)
	cd frontend && $(MAKE) dev

dev-dash-local: ## Ejecuta Dash localmente (sin Docker)
	cd dash-app && $(MAKE) run

# Base de datos
db-init: ## Inicializa la base de datos (Schema)
	@echo "Initializing DB..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask init-db

db-seed: ## Carga datos de prueba
	@echo "Seeding DB..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask seed-db

db-clean: ## Limpia la base de datos
	@echo "Cleaning DB..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask reset-db

db-reset: db-clean db-seed ## Reinicio completo de DB (Clean + Init + Seed)

# Testing
test: test-backend test-frontend ## Ejecuta todos los tests (Backend + Frontend)

test-backend: ## Ejecuta tests del backend
	cd backend && $(MAKE) test

test-frontend: ## Ejecuta tests del frontend
	cd frontend && $(MAKE) test

test-backend-only: ## Solo tests backend (alias)
	@$(MAKE) test-backend

test-frontend-only: ## Solo tests frontend (alias)
	@$(MAKE) test-frontend

# Docker General
docker-build: ## Construye las imágenes Docker
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml build

docker-up: ## Levanta contenedores en segundo plano
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d

docker-down: ## Detiene y elimina contenedores
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml down

docker-logs: ## Muestra logs de contenedores
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f

docker-rebuild-frontend: ## Reconstruye el contenedor de frontend (útil nuevas dependencias)
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V frontend

docker-rebuild-backend: ## Reconstruye el contenedor de backend
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V backend

docker-rebuild-all: ## Reconstruye todos los contenedores
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V

# Utilidades
lint: ## Ejecuta linters en backend y frontend
	cd backend && $(MAKE) lint
	cd frontend && $(MAKE) lint

format: ## Formatea el código
	cd backend && $(MAKE) format

clean: ## Limpia archivos temporales y cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
