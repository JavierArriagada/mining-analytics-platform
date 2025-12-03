# GUÍA DE COMANDOS MAKE

Esta guía explica todos los comandos `make` disponibles en el proyecto.

## 🚀 Inicio Rápido

```bash
# Configurar proyecto por primera vez
make setup-from-scratch

# Iniciar desarrollo
make dev

# Ver estado
make status

# Ver ayuda
make help
```

---

## 📦 Instalación

### `make install-all`
Instala todas las dependencias del proyecto (backend, frontend, dash).

```bash
make install-all
```

**Cuándo usar:**
- Primera vez que clonas el proyecto
- Después de `make clean-all`

---

### `make install-backend`
Instala solo dependencias del backend.

```bash
make install-backend
# Equivale a:
cd backend && pip install -r requirements.txt -r requirements-dev.txt
```

---

### `make install-frontend`
Instala solo dependencias del frontend.

```bash
make install-frontend
# Equivale a:
cd frontend && npm install
```

---

### `make install-dash`
Instala solo dependencias de Dash app.

```bash
make install-dash
# Equivale a:
cd dash-app && pip install -r requirements.txt
```

---

## 🏃 Desarrollo

### `make dev`
**🎯 COMANDO PRINCIPAL** - Inicia todo el proyecto en Docker.

```bash
make dev
```

**Inicia:**
- PostgreSQL en puerto 5476
- Backend API en http://localhost:5000
- Frontend en http://localhost:3000
- Dash App en http://localhost:8050

**Hot-reload:** ✅ Activado para todos los servicios

---

### `make dev-backend-docker`
Inicia solo el backend en Docker.

```bash
make dev-backend-docker
```

---

### `make dev-frontend-docker`
Inicia solo el frontend en Docker.

```bash
make dev-frontend-docker
```

---

### `make dev-dash-docker`
Inicia solo Dash app en Docker.

```bash
make dev-dash-docker
```

---

### `make dev-dash-local`
Ejecuta Dash app localmente (NO en Docker).

```bash
make dev-dash-local
# Dash corriendo en http://localhost:8050
```

**Requisitos:**
- Tener instaladas las dependencias: `make install-dash`
- Backend corriendo (para consumir API)

---

## 🗄️ Base de Datos

### `make db-init`
Crea las tablas en la base de datos.

```bash
make db-init
```

**Nota:** Solo crea tablas, NO inserta datos.

---

### `make db-seed`
Inserta datos de ejemplo en la base de datos.

```bash
make db-seed
```

**Crea:**
- Usuario admin (admin/admin)
- Usuario regular (user/user)
- Datos de minería de ejemplo

---

### `make db-clean`
Elimina todas las tablas de la base de datos.

```bash
make db-clean
```

⚠️ **ADVERTENCIA:** Esto borra TODOS los datos.

---

### `make db-reset`
Reset completo de la base de datos (clean + init + seed).

```bash
make db-reset
# Equivale a:
make db-clean
make db-init
make db-seed
```

---

## 🐳 Docker

### `make docker-build`
Construye las imágenes Docker.

```bash
make docker-build
```

**Cuándo usar:**
- Primera vez
- Después de cambios en Dockerfiles

---

### `make docker-up`
Inicia todos los contenedores en modo detached.

```bash
make docker-up
```

---

### `make docker-down`
Detiene y elimina todos los contenedores.

```bash
make docker-down
```

---

### `make docker-logs`
Muestra los logs de todos los contenedores.

```bash
make docker-logs

# Ver logs de un servicio específico:
make docker-logs | grep backend
```

---

### `make docker-rebuild-frontend`
**🔄 Reconstruye SOLO el contenedor de frontend.**

```bash
make docker-rebuild-frontend
```

**Cuándo usar:**
- Agregaste dependencias en `package.json`
- Cambios en `vite.config.ts`
- Cambios en archivos de configuración de build

**No necesitas usarlo para:**
- Cambios en componentes React
- Cambios en CSS
- Cambios de código normal

---

### `make docker-rebuild-backend`
Reconstruye solo el contenedor de backend.

```bash
make docker-rebuild-backend
```

**Cuándo usar:**
- Agregaste dependencias en `requirements.txt`
- Cambios en `Dockerfile.backend`

---

### `make docker-rebuild-dash`
Reconstruye solo el contenedor de Dash.

```bash
make docker-rebuild-dash
```

**Cuándo usar:**
- Agregaste dependencias en `dash-app/requirements.txt`

---

### `make docker-rebuild-all`
Reconstruye TODOS los contenedores desde cero.

```bash
make docker-rebuild-all
```

⚠️ Esto toma varios minutos. Usa rebuild específico cuando sea posible.

---

### `make docker-db-up`
Levanta solo la base de datos PostgreSQL.

```bash
make docker-db-up
```

**Útil cuando:**
- Quieres backend/frontend local pero DB en Docker

---

### `make docker-prune`
Limpia recursos Docker no utilizados.

```bash
make docker-prune
```

⚠️ **ADVERTENCIA:** Elimina TODOS los recursos Docker no usados en tu sistema (no solo de este proyecto).

---

## 🧪 Testing

### `make test`
Ejecuta todos los tests (backend + frontend).

```bash
make test
```

---

### `make test-backend`
Ejecuta solo tests del backend.

```bash
make test-backend
# Equivale a:
cd backend && pytest
```

---

### `make test-frontend`
Ejecuta solo tests del frontend.

```bash
make test-frontend
# Equivale a:
cd frontend && npm run test
```

---

## 🧹 Limpieza

### `make clean`
Limpia archivos temporales y cache.

```bash
make clean
```

**Elimina:**
- `__pycache__`
- `*.pyc`
- `node_modules`
- `dist`

---

### `make clean-all`
**🧹 LIMPIEZA COMPLETA** - Elimina TODO (Docker, dependencias, DB).

```bash
make clean-all
```

**Elimina:**
- Contenedores Docker
- Imágenes Docker del proyecto
- Volúmenes Docker
- node_modules
- Cache de Python
- Archivos de base de datos

⚠️ Después de esto, necesitas `make setup-from-scratch`

---

## 🔄 Setup Completo

### `make setup-from-scratch`
**🚀 CONFIGURACIÓN COMPLETA DESDE CERO**

```bash
make setup-from-scratch
```

**Hace TODO:**
1. Limpia proyecto completo
2. Instala dependencias
3. Construye imágenes Docker
4. Inicia base de datos
5. Inicializa y puebla base de datos

**Duración:** ~5-10 minutos

**Cuándo usar:**
- Primera vez que usas el proyecto
- El proyecto está completamente roto
- Quieres empezar fresco

---

### `make hard-reset`
Alias de `make setup-from-scratch`.

```bash
make hard-reset
```

---

## ℹ️ Información

### `make status`
Muestra el estado de todos los servicios.

```bash
make status
```

**Muestra:**
- Estado de contenedores Docker
- Imágenes Docker del proyecto

---

### `make info`
Muestra información general del proyecto.

```bash
make info
```

**Muestra:**
- URLs de todos los servicios
- Comandos principales
- Información útil

---

### `make help`
Muestra todos los comandos disponibles.

```bash
make help
```

---

## 🎯 Flujos de Trabajo Comunes

### Primera vez en el proyecto:

```bash
# 1. Clonar repo
git clone <repo-url>
cd mining-analytics-platform

# 2. Copiar .env
cp .env.example .env

# 3. Setup completo
make setup-from-scratch

# 4. Verificar
make status
make info
```

---

### Desarrollo diario:

```bash
# Iniciar todo
make dev

# Trabajar normalmente...

# Ver logs si algo falla
make docker-logs

# Detener al final del día
make docker-down
```

---

### Agregaste una dependencia npm:

```bash
# 1. Editar package.json
# 2. Reconstruir frontend
make docker-rebuild-frontend

# 3. Verificar que funciona
make dev
```

---

### Agregaste una dependencia Python:

```bash
# 1. Editar requirements.txt
# 2. Reconstruir backend
make docker-rebuild-backend

# 3. Verificar que funciona
make dev
```

---

### El proyecto está roto y no sabes por qué:

```bash
# Opción 1: Reinicio suave
make docker-down
make dev

# Opción 2: Reinicio medio
make clean-all
make install-all
make dev

# Opción 3: Reinicio nuclear 🔥
make hard-reset
```

---

## 📊 Tabla de Referencia Rápida

| Comando | Tiempo | Cuándo Usar |
|---------|--------|-------------|
| `make dev` | 10s | Inicio diario |
| `make docker-rebuild-frontend` | 2-3min | Nuevas deps npm |
| `make docker-rebuild-backend` | 1-2min | Nuevas deps pip |
| `make clean-all` | 30s | Limpiar todo |
| `make setup-from-scratch` | 5-10min | Primera vez / Reset total |
| `make db-reset` | 10s | Reset datos |
| `make status` | 1s | Ver estado |

---

## 🆘 Troubleshooting

**"make: command not found"**
```bash
# Windows (instalar Make):
choco install make

# O usar Git Bash que viene con make
```

**"Docker is not running"**
```bash
# Inicia Docker Desktop
```

**"Port already in use"**
```bash
# Ver qué está usando el puerto
netstat -ano | findstr :5000

# Matar proceso o cambiar puerto en .env
```

**"No space left on device"**
```bash
# Limpiar Docker
make docker-prune
```
