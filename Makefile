.DEFAULT_GOAL := help

.PHONY: help install-all install-backend install-frontend install-dash update-frontend dev dev-backend dev-frontend dev-dash db-init db-seed db-clean db-reset test test-backend test-frontend docker-build docker-up docker-down docker-logs lint format clean dev-db dev-backend-docker dev-frontend-docker dev-dash-docker dev-backend-local dev-frontend-local dev-dash-local setup-from-scratch clean-all hard-reset docker-rebuild-frontend docker-rebuild-backend docker-rebuild-dash docker-rebuild-all docker-db-up docker-prune status info wait-for-db

# ============================================================================
# INFORMACIÓN Y AYUDA
# ============================================================================

help: ## Muestra todos los comandos disponibles
	@echo "Mining Analytics Platform - Comandos Disponibles"
	@echo "------------------------------------------------"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

info: ## Muestra información del proyecto
	@echo "============================================"
	@echo "ℹ️  MINING ANALYTICS PLATFORM"
	@echo "============================================"
	@echo ""
	@echo "URLs disponibles:"
	@echo "  - Backend API:    http://localhost:5000"
	@echo "  - Frontend:       http://localhost:3000"
	@echo "  - Dash App:       http://localhost:8050"
	@echo "  - Dash Embedded:  http://localhost:5000/dash/"
	@echo "  - PostgreSQL:     localhost:5476"
	@echo ""
	@echo "Comandos principales:"
	@echo "  make dev              - Inicia todo en Docker"
	@echo "  make docker-stop      - Detiene servicios sin eliminarlos"
	@echo "  make docker-down      - Detiene y elimina contenedores"
	@echo "  make setup-from-scratch - Configura proyecto desde cero"
	@echo "  make clean-all        - Limpia todo"
	@echo "  make status           - Ver estado de servicios"
	@echo "  make help             - Ver todos los comandos"
	@echo ""

status: ## Muestra el estado de todos los servicios
	@echo "============================================"
	@echo "📊 ESTADO DE SERVICIOS"
	@echo "============================================"
	@echo ""
	@echo "Docker Containers:"
	@docker-compose -f docker-compose.yml -f docker-compose.dev.yml ps
	@echo ""
	@echo "Docker Images:"
	@docker images | grep -E "(REPOSITORY|mining-analytics)"
	@echo ""

# ============================================================================
# INSTALACIÓN
# ============================================================================

install-all: install-backend install-frontend install-dash ## Instala dependencias de todos los módulos

install-backend: ## Instala dependencias del backend
	cd backend && $(MAKE) install

install-frontend: ## Instala dependencias del frontend
	cd frontend && $(MAKE) install

install-dash: ## Instala dependencias de Dash app
	cd dash-app && $(MAKE) install

update-frontend: ## Actualiza dependencias del frontend
	cd frontend && $(MAKE) update

# ============================================================================
# DESARROLLO
# ============================================================================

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

dev-dash-local: ## Ejecuta Dash app localmente (NO Docker)
	cd dash-app && $(MAKE) dev

# ============================================================================
# BASE DE DATOS
# ============================================================================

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

# ============================================================================
# TESTING
# ============================================================================

test: test-backend test-frontend ## Ejecuta todos los tests (Backend + Frontend)

test-backend: ## Ejecuta tests del backend
	cd backend && $(MAKE) test

test-frontend: ## Ejecuta tests del frontend
	cd frontend && $(MAKE) test

test-backend-only: ## Solo tests backend (alias)
	@$(MAKE) test-backend

test-frontend-only: ## Solo tests frontend (alias)
	@$(MAKE) test-frontend

# ============================================================================
# DOCKER
# ============================================================================

docker-build: ## Construye las imágenes Docker
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml build

docker-up: ## Levanta contenedores en segundo plano
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d

docker-stop: ## Detiene contenedores sin eliminarlos
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml stop

docker-down: ## Detiene y elimina contenedores
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml down

docker-logs: ## Muestra logs de contenedores
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f

docker-db-up: ## Levanta solo la base de datos PostgreSQL
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d db

wait-for-db: ## Espera a que la base de datos esté lista
	@echo "⏳ Esperando a que PostgreSQL esté listo..."
	@until docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec -T db pg_isready -U mining_user -d mining_analytics > /dev/null 2>&1; do \
		echo "  PostgreSQL no está listo aún, esperando..."; \
		sleep 2; \
	done
	@echo "✅ PostgreSQL está listo!"

docker-rebuild-frontend: ## Reconstruye el contenedor de frontend (útil para nuevas dependencias)
	@echo "Reconstruyendo frontend..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V frontend
	@echo "✅ Frontend reconstruido. Los cambios en package.json deberían estar aplicados."

docker-rebuild-backend: ## Reconstruye el contenedor de backend
	@echo "Reconstruyendo backend..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V backend
	@echo "✅ Backend reconstruido."

docker-rebuild-dash: ## Reconstruye el contenedor de Dash
	@echo "Reconstruyendo Dash..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V dash
	@echo "✅ Dash reconstruido."

docker-rebuild-all: ## Reconstruye todos los contenedores
	@echo "Reconstruyendo TODOS los contenedores..."
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml down
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml build --no-cache
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d
	@echo "✅ Todos los contenedores reconstruidos."

docker-prune: ## Limpia recursos Docker no utilizados
	docker system prune -af --volumes
	@echo "⚠️  ADVERTENCIA: Esto eliminó TODOS los recursos Docker no utilizados"

# ============================================================================
# UTILIDADES
# ============================================================================

lint: ## Ejecuta linters en backend y frontend
	cd backend && $(MAKE) lint
	cd frontend && $(MAKE) lint

format: ## Formatea código
	cd backend && $(MAKE) format

clean: ## Limpia archivos temporales y cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	cd frontend && rm -rf node_modules dist
	cd backend && rm -rf __pycache__

clean-all: ## 🧹 Limpia TODO (Docker, node_modules, cache, DB)
	@echo "Deteniendo contenedores..."
	-docker-compose -f docker-compose.yml -f docker-compose.dev.yml down -v
	@echo "Eliminando imágenes del proyecto..."
	-@docker images | grep mining-analytics | awk '{print $$3}' | xargs -r docker rmi -f 2>/dev/null || true
	@echo "Limpiando node_modules y cache..."
	rm -rf frontend/node_modules frontend/dist
	rm -rf dash-app/app/__pycache__
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	@echo "Limpiando archivos de base de datos..."
	rm -rf data/*.db data/*.db-journal
	@echo "✅ Limpieza completa!"

# ============================================================================
# PROYECTO COMPLETO DESDE CERO
# ============================================================================

setup-from-scratch: ## 🚀 Configura TODO el proyecto desde cero
	@echo "============================================"
	@echo "🚀 CONFIGURACIÓN COMPLETA DEL PROYECTO"
	@echo "============================================"
	@echo ""
	@echo "Paso 1: Limpiando proyecto..."
	@$(MAKE) clean-all
	@echo ""
	@echo "Paso 2: Instalando dependencias locales..."
	@$(MAKE) install-all
	@echo ""
	@echo "Paso 3: Construyendo imágenes Docker..."
	@$(MAKE) docker-build
	@echo ""
	@echo "Paso 4: Iniciando servicios Docker..."
	@$(MAKE) docker-up
	@echo ""
	@echo "Paso 5: Esperando a que la base de datos esté lista..."
	@$(MAKE) wait-for-db
	@echo ""
	@echo "Paso 6: Inicializando y poblando base de datos..."
	@$(MAKE) db-reset
	@echo ""
	@echo "Paso 7: Deteniendo contenedores..."
	@$(MAKE) docker-stop
	@echo ""
	@echo "============================================"
	@echo "✅ PROYECTO LISTO E INSTALADO!"
	@echo "============================================"
	@echo ""
	@echo "Los servicios están DETENIDOS pero instalados y configurados."
	@echo ""
	@echo "Para iniciar los servicios usa:"
	@echo "  make docker-up       - Inicia en segundo plano"
	@echo "  make dev             - Inicia con logs visibles"
	@echo ""
	@echo "URLs disponibles cuando inicies:"
	@echo "  - Backend API:    http://localhost:5000"
	@echo "  - Frontend:       http://localhost:3000"
	@echo "  - Dash App:       http://localhost:8050"
	@echo ""
	@echo "Otros comandos útiles:"
	@echo "  make docker-stop     - Detiene servicios sin eliminarlos"
	@echo "  make docker-down     - Detiene y elimina contenedores"
	@echo "  make docker-logs     - Ver logs de los servicios"
	@echo "  make status          - Ver estado de los servicios"
	@echo ""

hard-reset: setup-from-scratch ## 🔄 Reset completo (alias de setup-from-scratch)
