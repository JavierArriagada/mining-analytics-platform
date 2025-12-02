.PHONY: install-all install-backend install-frontend install-dash dev dev-backend dev-frontend dev-dash db-init db-seed db-clean db-reset test test-backend test-frontend docker-build docker-up docker-down docker-logs lint format clean

# Instalación
install-all: install-backend install-frontend install-dash

install-backend:
	cd backend && $(MAKE) install

install-frontend:
	cd frontend && $(MAKE) install

install-dash:
	cd dash-app && $(MAKE) install

# Desarrollo
dev:
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up --build

dev-backend:
	cd backend && $(MAKE) run

dev-frontend:
	cd frontend && $(MAKE) dev

dev-dash:
	cd dash-app && $(MAKE) run

# Base de datos
db-init:
	@echo "Initializing DB..."
	# python scripts/init_db.py

db-seed:
	@echo "Seeding DB..."
	# python scripts/seed_database.py

db-clean:
	@echo "Cleaning DB..."
	# python scripts/clean_database.py

db-reset: db-clean db-init db-seed

# Testing
test: test-backend test-frontend

test-backend:
	cd backend && $(MAKE) test

test-frontend:
	cd frontend && $(MAKE) test

# Docker
docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

# Utilidades
lint:
	cd backend && $(MAKE) lint
	cd frontend && $(MAKE) lint

format:
	cd backend && $(MAKE) format

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
