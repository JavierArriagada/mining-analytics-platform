# Guía de Comandos Make

## 📋 Índice

- [Introducción](#introducción)
- [Comandos de Instalación](#comandos-de-instalación)
- [Comandos de Desarrollo](#comandos-de-desarrollo)
- [Comandos de Base de Datos](#comandos-de-base-de-datos)
- [Comandos de Testing](#comandos-de-testing)
- [Comandos de Docker](#comandos-de-docker)
- [Comandos de Utilidades](#comandos-de-utilidades)
- [Flujos de Trabajo Comunes](#flujos-de-trabajo-comunes)

---

## Introducción

Este proyecto utiliza **Makefiles** para simplificar y estandarizar los comandos de desarrollo. Hay un Makefile principal en la raíz y Makefiles específicos en `backend/`, `frontend/`, y `dash-app/`.

### ¿Por qué Make?

- ✅ **Simplicidad**: Un solo comando en lugar de múltiples
- ✅ **Consistencia**: Mismos comandos en todos los entornos
- ✅ **Documentación**: Los comandos sirven como documentación
- ✅ **Cross-platform**: Funciona en Windows (con Make instalado), Linux y macOS

### Ver Todos los Comandos Disponibles

```bash
# Desde la raíz
make help

# Desde backend
cd backend && make help

# Desde frontend
cd frontend && make help
```

---

## Comandos de Instalación

### `make install-all`

**Descripción:** Instala todas las dependencias del proyecto (backend, frontend, dash).

**Uso:**
```bash
make install-all
```

**Qué hace:**
1. Instala dependencias de Python en `backend/`
2. Instala dependencias de npm en `frontend/`
3. Instala dependencias de Python en `dash-app/`

**Cuándo usar:**
- Primera vez que clonas el proyecto
- Después de cambiar de rama con nuevas dependencias
- Después de hacer `git pull` con cambios en `requirements.txt` o `package.json`

---

### `make install-backend`

**Descripción:** Instala solo las dependencias del backend.

**Uso:**
```bash
make install-backend
```

**Qué hace:**
```bash
cd backend && pip install -r requirements.txt -r requirements-dev.txt
```

**Cuándo usar:**
- Solo trabajas en el backend
- Nuevas dependencias en `requirements.txt`

---

### `make install-frontend`

**Descripción:** Instala solo las dependencias del frontend.

**Uso:**
```bash
make install-frontend
```

**Qué hace:**
```bash
cd frontend && npm install
```

**Cuándo usar:**
- Solo trabajas en el frontend
- Nuevas dependencias en `package.json`

---

### `make install-dash`

**Descripción:** Instala solo las dependencias de Dash.

**Uso:**
```bash
make install-dash
```

**Qué hace:**
```bash
cd dash-app && pip install -r requirements.txt
```

---

## Comandos de Desarrollo

### `make dev`

**Descripción:** Levanta todos los servicios en Docker (desarrollo completo).

**Uso:**
```bash
make dev
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up
```

**Servicios levantados:**
- Backend (Flask) en http://localhost:5000
- Frontend (Vite) en http://localhost:3000
- Dash en http://localhost:8050
- PostgreSQL en localhost:5476

**Cuándo usar:**
- Desarrollo full-stack
- Quieres probar todo el sistema integrado
- No quieres instalar dependencias localmente

---

### `make dev-backend`

**Descripción:** Ejecuta el backend localmente (sin Docker).

**Uso:**
```bash
make dev-backend
```

**Qué hace:**
```bash
cd backend && flask run
```

**Requisitos previos:**
- Haber ejecutado `make install-backend`
- Tener un entorno virtual activado (recomendado)

**Cuándo usar:**
- Desarrollo enfocado en backend
- Debugging con breakpoints
- Hot-reload más rápido que Docker

---

### `make dev-frontend`

**Descripción:** Ejecuta el frontend localmente (sin Docker).

**Uso:**
```bash
make dev-frontend
```

**Qué hace:**
```bash
cd frontend && npm run dev
```

**Requisitos previos:**
- Haber ejecutado `make install-frontend`

**Cuándo usar:**
- Desarrollo enfocado en frontend
- Hot-reload instantáneo de Vite
- Debugging en navegador

---

### `make dev-dash`

**Descripción:** Ejecuta Dash localmente (sin Docker).

**Uso:**
```bash
make dev-dash
```

**Qué hace:**
```bash
cd dash-app && python app/app.py
```

---

### `make dev-backend-docker`

**Descripción:** Ejecuta solo el backend en Docker.

**Uso:**
```bash
make dev-backend-docker
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up backend
```

**Cuándo usar:**
- Quieres backend en Docker pero frontend local
- Problemas con dependencias locales de Python

---

### `make dev-frontend-docker`

**Descripción:** Ejecuta solo el frontend en Docker.

**Uso:**
```bash
make dev-frontend-docker
```

**Cuándo usar:**
- Quieres frontend en Docker pero backend local
- Problemas con dependencias locales de npm

---

### `make dev-dash-docker`

**Descripción:** Ejecuta solo Dash en Docker.

**Uso:**
```bash
make dev-dash-docker
```

---

### `make dev-db`

**Descripción:** Levanta solo la base de datos PostgreSQL en Docker.

**Uso:**
```bash
make dev-db
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up db
```

**Conexión:**
- Host: localhost
- Puerto: 5476
- Usuario: postgres
- Password: postgres
- Database: mining_analytics

**Cuándo usar:**
- Desarrollo local con PostgreSQL
- No quieres usar SQLite
- Testing de queries

---

## Comandos de Base de Datos

### `make db-init`

**Descripción:** Inicializa la base de datos (crea tablas).

**Uso:**
```bash
make db-init
```

**Qué hace:**
```bash
cd backend && flask db-init
```

**Cuándo usar:**
- Primera vez que configuras el proyecto
- Después de borrar la base de datos
- Después de cambios en modelos (con migraciones)

---

### `make db-seed`

**Descripción:** Puebla la base de datos con datos de ejemplo.

**Uso:**
```bash
make db-seed
```

**Qué hace:**
```bash
cd backend && flask seed-db
```

**Datos creados:**
- Usuario `admin` (password: `admin`)
- Usuario `user` (password: `user`)
- Datos de proceso desde CSV

**Cuándo usar:**
- Después de `make db-init`
- Para testing con datos reales
- Después de `make db-clean`

---

### `make db-clean`

**Descripción:** Limpia la base de datos (borra todas las tablas).

**Uso:**
```bash
make db-clean
```

**⚠️ ADVERTENCIA:** Esto borra TODOS los datos.

**Qué hace:**
```bash
cd backend && python scripts/clean_database.py
```

**Cuándo usar:**
- Resetear el estado de la BD
- Antes de re-seed con datos nuevos
- Problemas con migraciones

---

### `make db-reset`

**Descripción:** Resetea completamente la base de datos (clean + init + seed).

**Uso:**
```bash
make db-reset
```

**Qué hace:**
```bash
make db-clean
make db-init
make db-seed
```

**Cuándo usar:**
- Empezar desde cero
- Después de cambios mayores en modelos
- Estado corrupto de la BD

---

## Comandos de Testing

### `make test`

**Descripción:** Ejecuta todos los tests del proyecto.

**Uso:**
```bash
make test
```

**Qué hace:**
```bash
make test-backend
make test-frontend
```

---

### `make test-backend`

**Descripción:** Ejecuta los tests del backend con pytest.

**Uso:**
```bash
make test-backend
```

**Qué hace:**
```bash
cd backend && PYTHONPATH=. pytest -v
```

**Tests ejecutados:**
- Tests de modelos
- Tests de repositorios
- Tests de servicios
- Tests de API endpoints
- Tests de database factory

**Cuándo usar:**
- Antes de hacer commit
- Después de cambios en backend
- CI/CD pipeline

---

### `make test-frontend`

**Descripción:** Ejecuta los tests del frontend.

**Uso:**
```bash
make test-frontend
```

**Qué hace:**
```bash
cd frontend && npm run test
```

**Nota:** Actualmente es un placeholder. Tests reales se implementarán con Vitest.

---

## Comandos de Docker

### `make docker-build`

**Descripción:** Construye todas las imágenes Docker.

**Uso:**
```bash
make docker-build
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml build
```

**Cuándo usar:**
- Primera vez que usas Docker
- Después de cambios en Dockerfiles
- Después de cambios en dependencias

---

### `make docker-up`

**Descripción:** Levanta todos los contenedores (sin rebuild).

**Uso:**
```bash
make docker-up
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d
```

**Modo:** Detached (corre en background)

---

### `make docker-down`

**Descripción:** Detiene y elimina todos los contenedores.

**Uso:**
```bash
make docker-down
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml down
```

**Nota:** Los volúmenes persisten (datos de BD se mantienen).

---

### `make docker-logs`

**Descripción:** Muestra los logs de todos los contenedores.

**Uso:**
```bash
make docker-logs
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f
```

**Modo:** Follow (actualización en tiempo real)

**Tip:** Usa `Ctrl+C` para salir.

---

### `make docker-rebuild-frontend`

**Descripción:** Reconstruye solo el contenedor de frontend.

**Uso:**
```bash
make docker-rebuild-frontend
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V frontend
```

**Cuándo usar:**
- Nuevas dependencias en `package.json`
- Cambios en `Dockerfile.frontend`
- Problemas con cache de npm

---

### `make docker-rebuild-backend`

**Descripción:** Reconstruye solo el contenedor de backend.

**Uso:**
```bash
make docker-rebuild-backend
```

**Cuándo usar:**
- Nuevas dependencias en `requirements.txt`
- Cambios en `Dockerfile.backend`
- Problemas con cache de pip

---

### `make docker-rebuild-all`

**Descripción:** Reconstruye todos los contenedores desde cero.

**Uso:**
```bash
make docker-rebuild-all
```

**Qué hace:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build --force-recreate -V
```

**Cuándo usar:**
- Problemas persistentes con Docker
- Cambios mayores en configuración
- Limpiar cache completamente

---

## Comandos de Utilidades

### `make lint`

**Descripción:** Ejecuta linters en backend y frontend.

**Uso:**
```bash
make lint
```

**Qué hace:**
```bash
cd backend && make lint
cd frontend && make lint
```

**Backend:** flake8, black (check)  
**Frontend:** eslint

---

### `make format`

**Descripción:** Formatea el código automáticamente.

**Uso:**
```bash
make format
```

**Qué hace:**
```bash
cd backend && make format
cd frontend && make format
```

**Backend:** black, isort  
**Frontend:** prettier (si está configurado)

---

### `make clean`

**Descripción:** Limpia archivos temporales y cache.

**Uso:**
```bash
make clean
```

**Qué hace:**
```bash
cd backend && make clean
cd frontend && make clean
```

**Elimina:**
- `__pycache__/`
- `*.pyc`
- `node_modules/` (si se especifica)
- `.pytest_cache/`
- `dist/`, `build/`

---

## Flujos de Trabajo Comunes

### 🚀 Primer Setup del Proyecto

```bash
# 1. Clonar el repositorio
git clone <repo-url>
cd mining-analytics-platform

# 2. Instalar dependencias
make install-all

# 3. Configurar variables de entorno
cp .env.example .env
# Editar .env según necesidad

# 4. Inicializar base de datos
make db-init
make db-seed

# 5. Levantar servicios
make dev
```

---

### 💻 Desarrollo Local (Sin Docker)

```bash
# Terminal 1: Backend
make dev-backend

# Terminal 2: Frontend
make dev-frontend

# Terminal 3: Base de datos (opcional)
make dev-db
```

---

### 🐳 Desarrollo con Docker

```bash
# Levantar todo
make dev

# Ver logs
make docker-logs

# Detener
make docker-down
```

---

### 🔄 Actualizar Dependencias

```bash
# Si cambiaron dependencias de backend
make install-backend
make docker-rebuild-backend  # Si usas Docker

# Si cambiaron dependencias de frontend
make install-frontend
make docker-rebuild-frontend  # Si usas Docker
```

---

### 🧪 Testing Antes de Commit

```bash
# Ejecutar tests
make test

# Ejecutar linters
make lint

# Formatear código
make format

# Si todo pasa, hacer commit
git add .
git commit -m "feat: nueva funcionalidad"
```

---

### 🗄️ Resetear Base de Datos

```bash
# Opción 1: Reset completo
make db-reset

# Opción 2: Manual
make db-clean
make db-init
make db-seed
```

---

### 🐛 Debugging con Docker

```bash
# Ver logs de un servicio específico
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f backend

# Entrar a un contenedor
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend bash

# Reiniciar un servicio
docker-compose -f docker-compose.yml -f docker-compose.dev.yml restart backend
```

---

### 🏗️ Build de Producción

```bash
# Backend
cd backend
# No hay build, solo asegurar dependencias

# Frontend
cd frontend
npm run build
# Output en: dist/
```

---

## Tips y Mejores Prácticas

### 1. Usar Entorno Virtual para Python

```bash
# Crear
python -m venv venv

# Activar
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Luego
make install-backend
```

### 2. Variables de Entorno

Siempre copia `.env.example` a `.env` y ajusta según tu entorno:

```bash
cp .env.example .env
```

### 3. Docker vs Local

**Usa Docker cuando:**
- Quieres un entorno consistente
- Trabajas en equipo
- Tienes problemas con dependencias locales

**Usa Local cuando:**
- Desarrollo rápido con hot-reload
- Debugging con breakpoints
- Mejor performance

### 4. Orden de Comandos

Para un setup limpio:
```bash
make install-all
make db-reset
make dev
```

### 5. Troubleshooting

Si algo no funciona:
```bash
# 1. Limpiar
make clean
make docker-down

# 2. Reinstalar
make install-all

# 3. Rebuild Docker
make docker-rebuild-all

# 4. Reset BD
make db-reset
```

---

## Comandos Específicos por Módulo

### Backend (`cd backend && make <comando>`)

```bash
make install    # Instalar dependencias
make test       # Ejecutar tests
make lint       # Linter
make format     # Formatear código
make run        # Ejecutar Flask
make clean      # Limpiar cache
```

### Frontend (`cd frontend && make <comando>`)

```bash
make install    # npm install
make dev        # npm run dev
make build      # npm run build
make test       # npm run test
make lint       # npm run lint
make clean      # Limpiar node_modules
```

### Dash (`cd dash-app && make <comando>`)

```bash
make install    # Instalar dependencias
make run        # Ejecutar Dash
```

---

## Resumen de Comandos Más Usados

| Comando | Descripción | Frecuencia |
|---------|-------------|------------|
| `make dev` | Levantar todo en Docker | ⭐⭐⭐⭐⭐ |
| `make dev-backend` | Backend local | ⭐⭐⭐⭐ |
| `make dev-frontend` | Frontend local | ⭐⭐⭐⭐ |
| `make install-all` | Instalar todo | ⭐⭐⭐ |
| `make db-reset` | Resetear BD | ⭐⭐⭐ |
| `make test` | Ejecutar tests | ⭐⭐⭐ |
| `make docker-logs` | Ver logs | ⭐⭐⭐ |
| `make docker-rebuild-all` | Rebuild completo | ⭐⭐ |
| `make lint` | Linter | ⭐⭐ |
| `make format` | Formatear | ⭐⭐ |

---

## Ayuda Adicional

Para ver todos los comandos disponibles con descripciones:

```bash
make help
```

Para problemas específicos, consulta la documentación de cada fase:
- [Fase 0: Planificación](FASE_0_PLANIFICACION.md)
- [Fase 1: Infraestructura](FASE_1_INFRAESTRUCTURA.md)
- [Fase 2: Backend Core](FASE_2_BACKEND_CORE.md)
- [Fase 2.1: API REST](backend/FASE_2.1_DOCUMENTACION.md)
- [Fase 3: Frontend](FASE_3_FRONTEND.md)
