# Mining Analytics Platform - Índice de Documentación

## 📚 Guía de Navegación

Este proyecto está documentado en múltiples fases. Sigue esta guía para encontrar lo que necesitas.

---

## 🗺️ Fases del Proyecto

### [Fase 0: Planificación y Arquitectura](file:///FASE_0_PLANIFICACION.md)
**Objetivo**: Planificar arquitectura antes de codear

**Contenido**:
- Documento de arquitectura completo
- Stack tecnológico elegido
- Schema de base de datos
- Contratos de API
- Roadmap de 8 fases

**Lee esto si**: Quieres entender las decisiones de diseño

---

### [Fase 1: Infraestructura Base](file:///FASE_1_INFRAESTRUCTURA.md)
**Objetivo**: Estructura de carpetas, Docker, Makefiles

**Contenido**:
- Estructura completa del proyecto
- Docker Compose configuration
- Makefiles para automatización
- Archivos de configuración (.env, .gitignore)

**Lee esto si**: Necesitas configurar el entorno de desarrollo

---

### [Fase 2: Backend Core](file:///FASE_2_BACKEND_CORE.md)
**Objetivo**: Modelos, repositorios, Database Factory

**Contenido**:
- Application Factory Pattern
- Database Factory (SQLite/PostgreSQL/MSSQL)
- Modelos SQLAlchemy (User, MiningData, KPISnapshot)
- Repositorios (patrón Repository)
- Scripts de datos (download, seed, clean)
- CLI commands (flask init-db, seed-db)

**Lee esto si**: Trabajas con modelos o base de datos

---

### [Fase 2.1: API REST y Servicios](file:///backend/FASE_2.1_DOCUMENTACION.md)
**Objetivo**: Servicios de negocio y API REST

**Contenido**:
- Servicios (ProcessDataService, KPIService, PandasAnalyticsService)
- API Blueprints (health, process-data, kpis, analytics)
- Schemas de validación (Marshmallow)
- Error handling y paginación
- Tests de API

**Lee esto si**: Vas a consumir la API o desarrollar endpoints

---

## 📖 Documentos Adicionales

### Backend
- [`backend/README.md`](file:///backend/README.md) - Overview del backend
- [`backend/API_REFERENCE.md`](file:///backend/API_REFERENCE.md) - Referencia rápida de API
- [`backend/tests/README.md`](file:///backend/tests/README.md) - Guía de testing

### Raíz
- [`README.md`](file:///README.md) - Descripción general del proyecto
- [`.env.example`](file:///.env.example) - Template de variables de entorno
- [`Makefile`](file:///Makefile) - Comandos principales

---

## 🚀 Inicio Rápido

### Por Dónde Empezar

**Si eres nuevo en el proyecto**:
1. Lee [`FASE_0_PLANIFICACION.md`](file:///FASE_0_PLANIFICACION.md) - Entiende la arquitectura
2. Lee [`FASE_1_INFRAESTRUCTURA.md`](file:///FASE_1_INFRAESTRUCTURA.md) - Configura el entorno
3. Sigue las instrucciones de setup

**Si quieres desarrollar**:
1. Configura entorno siguiendo Fase 1
2. Lee [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) para modelos
3. Lee [`backend/FASE_2.1_DOCUMENTACION.md`](file:///backend/FASE_2.1_DOCUMENTACION.md) para API

**Si solo quieres usar la API**:
1. Lee [`backend/API_REFERENCE.md`](file:///backend/API_REFERENCE.md) - Referencia rápida
2. Ejemplos con curl incluidos

---

## 🔍 Buscar por Tema

### Configuración
- **Docker**: [`FASE_1_INFRAESTRUCTURA.md`](file:///FASE_1_INFRAESTRUCTURA.md) → Sección "Docker Configuration"
- **Variables de entorno**: [`.env.example`](file:///.env.example) o [`FASE_1_INFRAESTRUCTURA.md`](file:///FASE_1_INFRAESTRUCTURA.md) → Sección "Archivos de Configuración"
- **Makefiles**: [`FASE_1_INFRAESTRUCTURA.md`](file:///FASE_1_INFRAESTRUCTURA.md) → Sección "Makefiles"

### Base de Datos
- **Modelos**: [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) → Sección "Modelos SQLAlchemy"
- **Database Factory**: [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) → Sección "Database Factory Pattern"
- **Scripts de datos**: [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) → Sección "Scripts de Datos"
- **Cambiar BD**: [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) → Sección "Cambiar de Base de Datos"

### API REST
- **Endpoints**: [`backend/API_REFERENCE.md`](file:///backend/API_REFERENCE.md)
- **Servicios**: [`backend/FASE_2.1_DOCUMENTACION.md`](file:///backend/FASE_2.1_DOCUMENTACION.md) → Sección "Arquitectura de la Capa de Servicios"
- **Ejemplos**: [`backend/FASE_2.1_DOCUMENTACION.md`](file:///backend/FASE_2.1_DOCUMENTACION.md) → Cada endpoint tiene ejemplos

### Testing
- **Guía de tests**: [`backend/tests/README.md`](file:///backend/tests/README.md)
- **Ejecutar tests**: [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) → Sección "Testing"
- **Tests de API**: [`backend/FASE_2.1_DOCUMENTACION.md`](file:///backend/FASE_2.1_DOCUMENTACION.md) → Sección "Testing"

### Desarrollo
- **Agregar endpoint**: [`backend/README.md`](file:///backend/README.md) → Sección "Desarrollo"
- **Agregar modelo**: [`backend/README.md`](file:///backend/README.md) → Sección "Desarrollo"
- **Comandos útiles**: Cualquier README tiene sección de comandos

---

## 🎯 Roadmap del Proyecto

- ✅ **Fase 0**: Planificación
- ✅ **Fase 1**: Infraestructura
- ✅ **Fase 2**: Backend Core
- ✅ **Fase 2.1**: API REST
- 🔄 **Fase 3**: Frontend React (pendiente)
- 🔄 **Fase 4**: Dashboards Dash (pendiente)
- 🔄 **Fase 5**: Módulo Pandas (pendiente)
- 🔄 **Fase 6**: Autenticación JWT (pendiente)
- 🔄 **Fase 7**: Docker CI/CD (pendiente)
- 🔄 **Fase 8**: Testing Integración (pendiente)

---

## 📞 Contacto y Recursos

### Archivos de Referencia Rápida
| Necesito... | Archivo |
|-------------|---------|
| Comandos make | [`Makefile`](file:///Makefile) |
| Endpoints API | [`backend/API_REFERENCE.md`](file:///backend/API_REFERENCE.md) |
| Configurar .env | [`.env.example`](file:///.env.example) |
| Ejecutar tests | [`backend/tests/README.md`](file:///backend/tests/README.md) |
| Crear modelo | [`FASE_2_BACKEND_CORE.md`](file:///FASE_2_BACKEND_CORE.md) |

### Stack Tecnológico
- **Backend**: Flask 3.x, SQLAlchemy, Marshmallow, Pytest
- **Frontend**: React 18+, Vite, TypeScript, TailwindCSS
- **Dashboards**: Dash Plotly, Pandas
- **Base de Datos**: PostgreSQL (prod), SQLite (dev/test)
- **DevOps**: Docker, Docker Compose, GitHub Actions

---

**Última actualización**: Fase 2.1 completada
