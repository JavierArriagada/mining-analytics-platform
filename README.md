# Mining Analytics Platform

Plataforma de analítica para minería con React, Flask y Dash.

## 📚 Documentación

**¡IMPORTANTE!** Este proyecto tiene documentación completa organizada por fases:

- 📖 **[ÍNDICE DE DOCUMENTACIÓN](DOCUMENTACION_INDICE.md)** ← **EMPIEZA AQUÍ**

### Documentación por Fase
- [Fase 0: Planificación y Arquitectura](FASE_0_PLANIFICACION.md)
- [Fase 1: Infraestructura Base](FASE_1_INFRAESTRUCTURA.md)
- [Fase 2: Backend Core](FASE_2_BACKEND_CORE.md)
- [Fase 2.1: API REST y Servicios](backend/FASE_2.1_DOCUMENTACION.md)

### Referencias Rápidas
- [API Reference](backend/API_REFERENCE.md) - Endpoints y ejemplos
- [Testing Guide](backend/tests/README.md) - Cómo ejecutar tests
- [Backend README](backend/README.md) - Backend overview

## Arquitectura

Ver `FASE_0_PLANIFICACION.md` para detalles completos de arquitectura y decisiones de diseño.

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
