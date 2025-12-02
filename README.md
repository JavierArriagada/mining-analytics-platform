# Mining Analytics Platform

Plataforma de analítica para minería con React, Flask y Dash.

## Arquitectura

Ver `architecture_plan.md` para detalles completos.

## Requisitos Previos

- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- Make (opcional, para usar el Makefile)

## Instalación Rápida

1. Clonar el repositorio
2. Copiar `.env.example` a `.env`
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

## Conexión a Base de Datos (DBeaver / PgAdmin)

Para conectarte a la base de datos PostgreSQL corriendo en Docker:

- **Tipo de Base de Datos**: PostgreSQL
- **Host**: `localhost`
- **Port**: `5476`
- **Database**: `mining_analytics`
- **Username**: `mining_user`
- **Password**: `mining_pass`

> **Nota**: Asegúrate de que el contenedor de base de datos esté corriendo (`make dev-db` o `make dev`).

## Comandos Útiles

- `make install-all`: Instala todas las dependencias locales.
- `make db-reset`: Reinicia la base de datos (Borra + Inicializa + Carga datos mock).
- `make docker-down`: Detiene y elimina todos los contenedores.

## Estructura

- `/backend`: API Flask
- `/frontend`: App React
- `/dash-app`: App Dash Plotly
- `/docker`: Configuración de contenedores
