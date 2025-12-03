# Mining Analytics Platform

Plataforma de analítica para minería con React, Flask y Dash.

## 📚 Documentación

**¡IMPORTANTE!** Este proyecto tiene documentación completa organizada por componentes:

- 📖 **[ÍNDICE DE DOCUMENTACIÓN](docs/README.md)** ← **EMPIEZA AQUÍ**
- 🗂️ **[ESTRUCTURA DE DOCUMENTACIÓN](docs/ESTRUCTURA_DOCUMENTACION.md)** - Mapa completo de docs

### Documentación por Componente

#### Backend
- [Backend README](docs/backend/README.md) - Guía principal
- [API Reference](docs/backend/API_REFERENCE.md) - Endpoints y ejemplos
- [API Completa](docs/backend/FASE_2.1_DOCUMENTACION.md) - Documentación detallada
- [Testing Backend](docs/backend/TESTING.md) - Guía de testing

#### Frontend
- [Frontend README](docs/frontend/README.md) - Guía principal
- [Testing Frontend](docs/frontend/TESTING.md) - Testing con Vitest

#### Dash App
- [Dash App README](docs/dash-app/README.md) - Aplicación de visualización

#### Base de Datos
- [Database Setup](docs/database/DATABASE_SETUP.md) - PostgreSQL, SQLite, MSSQL, Cloud

### Referencias Rápidas
- [Quick Reference](docs/guides/QUICK_REFERENCE.md) - Comandos esenciales
- [Guía de Comandos Make](docs/guides/MAKEFILE_GUIDE.md) - Todos los comandos
- [Testing Guide](docs/testing/TESTING_GUIDE.md) - Guía general de testing
- [Hot Reload](docs/guides/HOT_RELOAD.md) - Configuración de desarrollo
- [Verificación](docs/guides/VERIFICACION.md) - Checklist de deployment

## Arquitectura

Ver `docs/FASE_0_PLANIFICACION.md` para detalles completos de arquitectura y decisiones de diseño.

## 🚀 Quick Start

```bash
# 1. Copiar variables de entorno
cp .env.example .env

# 2. Setup completo del proyecto (primera vez)
make setup-from-scratch

# 3. Iniciar desarrollo
make dev

# 4. Acceder a:
#    - Frontend: http://localhost:3000
#    - Backend API: http://localhost:5000
#    - Dash App: http://localhost:8050
#    - Dash Embedded: http://localhost:5000/dash/
```

### Comandos más útiles:

```bash
make dev                    # Inicia todo en Docker
make status                 # Ver estado de servicios
make docker-logs            # Ver logs
make db-reset               # Reset base de datos
make clean-all              # Limpia todo
make docker-rebuild-frontend # Rebuild frontend (nuevas deps)
make help                   # Ver todos los comandos
```

📖 **[Ver guía completa de comandos →](docs/guides/MAKEFILE_GUIDE.md)**

---

## Requisitos Previos

- Docker & Docker Compose
- Python 3.11+
- Node.js 22.12+ (requerido por Vite 7)
- Make (opcional, para usar el Makefile)

## Instalación Rápida

1. Clonar el repositorio
2. Copiar `.env.example` a `.env`
   ```bash
   cp .env.example .env
   ```
   > **Nota**: El archivo `.env.example` está configurado por defecto para usar PostgreSQL con Docker. Si quieres usar otra base de datos, consulta [DATABASE_SETUP.md](docs/database/DATABASE_SETUP.md).
3. Ejecutar `make install-all` (o instalar dependencias manualmente)
## Ejecución de Servicios

Tienes dos formas de levantar el entorno de desarrollo:

### Opción A: Todo en uno (Recomendado para inicio rápido)
Levanta todos los servicios (Backend, Frontend, Dash, DB) en una sola terminal.
```bash
make dev
```

### Opción B: Servicios Separados (Recomendado para debugging)
Permite ver los logs de cada servicio en terminales independientes. Debes abrir 4 terminales:

1. **Base de Datos** (Esencial para que funcionen los demás):
   ```bash
   make dev-db
   ```

2. **Backend API**:
   ```bash
   make dev-backend-docker
   ```

3. **Frontend React**:
   ```bash
   make dev-frontend-docker
   ```

4. **Dash App**:
   ```bash
   make dev-dash-docker
   ```

## Configuración de Base de Datos

### PostgreSQL con Docker (Por defecto)

El proyecto está configurado por defecto para usar PostgreSQL con Docker. Después de ejecutar `make dev-db`, puedes conectarte con:

- **Tipo de Base de Datos**: PostgreSQL
- **Host**: `localhost`
- **Port**: `5476`
- **Database**: `mining_analytics`
- **Username**: `mining_user`
- **Password**: `mining_pass`

### Otras Bases de Datos

El sistema soporta múltiples bases de datos:
- **PostgreSQL** (Docker, local, o en la nube - AWS RDS, Google Cloud SQL, Azure)
- **SQLite** (para desarrollo rápido sin Docker)
- **Microsoft SQL Server** (para entornos corporativos)

Para cambiar de base de datos o configurar bases de datos en la nube, consulta la guía completa: [DATABASE_SETUP.md](docs/database/DATABASE_SETUP.md)

### Verificar Conexión

```bash
curl http://localhost:5000/api/health/db
```

Debe retornar `"db_type": "postgresql"` (no "sqlite").

## Comandos Útiles

- `make install-all`: Instala todas las dependencias locales.
- `make db-reset`: Reinicia la base de datos (Borra + Inicializa + Carga datos mock).
- `make docker-down`: Detiene y elimina todos los contenedores.

## Estructura

- `/backend`: API Flask
- `/frontend`: App React
- `/dash-app`: App Dash Plotly
- `/docker`: Configuración de contenedores
