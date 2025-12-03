# 📚 Índice de Documentación - Mining Analytics Platform

## 🎯 Inicio Rápido

**¿Primera vez en el proyecto?** Empieza aquí:

1. 📖 [Guía de Comandos Make](MAKEFILE_GUIDE.md) - **LÉEME PRIMERO**
2. 🏗️ [Fase 0: Planificación](FASE_0_PLANIFICACION.md) - Arquitectura general
3. ⚙️ [Setup Inicial](#setup-inicial) - Comandos para empezar

---

## 📂 Documentación por Fase

### Fase 0: Planificación y Arquitectura
**Archivo:** [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)

**Contenido:**
- Arquitectura de alto nivel
- Diagrama de componentes
- Decisiones tecnológicas
- Plan de fases
- Contratos de API
- Schema de base de datos

**Cuándo leer:** Antes de empezar a desarrollar, para entender la visión completa.

---

### Fase 1: Infraestructura Base
**Archivo:** [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md)

**Contenido:**
- Estructura de carpetas del proyecto
- Configuración de Docker
- Docker Compose (desarrollo y producción)
- Makefiles
- Variables de entorno
- Configuración de servicios

**Cuándo leer:** Al configurar el entorno de desarrollo por primera vez.

---

### Fase 2: Backend Core
**Archivo:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md)

**Contenido:**
- Application Factory Pattern
- Database Factory (SQLite, PostgreSQL, MSSQL)
- Modelos SQLAlchemy (User, MiningData, KPISnapshot)
- Repositorios (CRUD operations)
- Scripts de datos (seed, clean)
- Comandos CLI de Flask
- Tests unitarios

**Cuándo leer:** Al trabajar con modelos, base de datos o lógica de backend.

---

### Fase 2.1: API REST y Servicios
**Archivo:** [backend/FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md)

**Contenido:**
- Capa de servicios (ProcessDataService, KPIService, PandasAnalyticsService)
- API Blueprints y endpoints
- Schemas de validación (Marshmallow)
- Manejo de errores
- Paginación
- Tests de API

**Cuándo leer:** Al consumir o extender la API REST.

**Referencia rápida:** [API Reference](backend/API_REFERENCE.md)

---

### Fase 3: Frontend React/TypeScript
**Archivo:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md)

**Contenido:**
- Decisiones de arquitectura (Vite, TypeScript, TailwindCSS)
- Stack tecnológico completo
- Estructura de componentes
- Gestión de estado (Zustand, React Query)
- Integración con API
- Páginas implementadas (Dashboard, Process Data, Analytics)
- Tema y diseño
- Guía de ejecución
- Troubleshooting

**Cuándo leer:** Al trabajar en el frontend o integrar con la API.

---

## 🛠️ Guías de Referencia

### Comandos Make
**Archivo:** [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md)

**Contenido:**
- Todos los comandos Make disponibles
- Descripción detallada de cada comando
- Cuándo usar cada comando
- Flujos de trabajo comunes
- Tips y mejores prácticas

**Cuándo leer:** Constantemente. Es tu referencia principal para ejecutar tareas.

---

### API Reference
**Archivo:** [backend/API_REFERENCE.md](backend/API_REFERENCE.md)

**Contenido:**
- Todos los endpoints disponibles
- Request/Response examples
- Códigos de error
- Autenticación
- Paginación

**Cuándo leer:** Al consumir la API desde el frontend o herramientas externas.

---

### Testing Guide
**Archivo:** [backend/tests/README.md](backend/tests/README.md)

**Contenido:**
- Cómo ejecutar tests
- Estructura de tests
- Fixtures de pytest
- Ejemplos de tests

**Cuándo leer:** Al escribir o ejecutar tests.

---

## 🚀 Setup Inicial

### Opción 1: Setup Completo con Docker

```bash
# 1. Clonar repositorio
git clone <repo-url>
cd mining-analytics-platform

# 2. Configurar variables de entorno
cp .env.example .env
# Editar .env según necesidad

# 3. Levantar servicios
make dev

# 4. Acceder a:
# - Frontend: http://localhost:3000
# - Backend: http://localhost:5000
# - Dash: http://localhost:8050
```

### Opción 2: Setup Local (Sin Docker)

```bash
# 1. Instalar dependencias
make install-all

# 2. Configurar variables de entorno
cp .env.example .env

# 3. Inicializar base de datos
make db-init
make db-seed

# 4. Terminal 1: Backend
make dev-backend

# 5. Terminal 2: Frontend
make dev-frontend
```

---

## 📖 Guías por Rol

### Para Desarrolladores Frontend

**Lectura recomendada:**
1. [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md) - Comandos básicos
2. [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md) - Arquitectura frontend
3. [backend/API_REFERENCE.md](backend/API_REFERENCE.md) - Endpoints disponibles

**Comandos frecuentes:**
```bash
make dev-frontend          # Desarrollo local
make dev-backend-docker    # Backend en Docker
make install-frontend      # Actualizar dependencias
```

---

### Para Desarrolladores Backend

**Lectura recomendada:**
1. [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md) - Comandos básicos
2. [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md) - Modelos y repositorios
3. [backend/FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md) - API y servicios
4. [backend/tests/README.md](backend/tests/README.md) - Testing

**Comandos frecuentes:**
```bash
make dev-backend           # Desarrollo local
make dev-frontend-docker   # Frontend en Docker
make test-backend          # Ejecutar tests
make db-reset              # Resetear BD
```

---

### Para DevOps / Infraestructura

**Lectura recomendada:**
1. [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md) - Docker y configuración
2. [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md) - Comandos Docker

**Comandos frecuentes:**
```bash
make docker-build          # Build imágenes
make docker-up             # Levantar servicios
make docker-down           # Detener servicios
make docker-logs           # Ver logs
make docker-rebuild-all    # Rebuild completo
```

---

### Para QA / Testing

**Lectura recomendada:**
1. [backend/tests/README.md](backend/tests/README.md) - Guía de testing
2. [backend/API_REFERENCE.md](backend/API_REFERENCE.md) - Endpoints para probar

**Comandos frecuentes:**
```bash
make test                  # Todos los tests
make test-backend          # Tests backend
make db-reset              # Datos frescos
```

---

## 🗺️ Roadmap de Fases

### ✅ Completadas

- [x] **Fase 0:** Planificación y Arquitectura
- [x] **Fase 1:** Infraestructura Base
- [x] **Fase 2:** Backend Core
- [x] **Fase 2.1:** API REST y Servicios
- [x] **Fase 3:** Frontend React/TypeScript

### 🚧 En Progreso

- [ ] **Fase 4:** Dashboards Dash

### 📅 Pendientes

- [ ] **Fase 5:** Módulo Pandas (Demo)
- [ ] **Fase 6:** Autenticación y Autorización
- [ ] **Fase 7:** Docker y CI/CD
- [ ] **Fase 8:** Testing y Documentación Final

---

## 🔍 Búsqueda Rápida

### ¿Cómo hago...?

| Tarea | Documentación | Comando |
|-------|---------------|---------|
| Levantar el proyecto | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#make-dev) | `make dev` |
| Instalar dependencias | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#make-install-all) | `make install-all` |
| Resetear base de datos | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#make-db-reset) | `make db-reset` |
| Ejecutar tests | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#make-test) | `make test` |
| Ver logs de Docker | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#make-docker-logs) | `make docker-logs` |
| Crear un componente | [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#componentes-principales) | - |
| Agregar endpoint | [backend/FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md) | - |
| Agregar modelo | [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md#modelos) | - |

---

## 📞 Soporte y Contribución

### Encontré un Bug

1. Verificar que no sea un problema de configuración (revisar `.env`)
2. Revisar la sección de Troubleshooting en la documentación relevante
3. Ejecutar `make clean && make install-all && make db-reset`
4. Si persiste, crear un issue con:
   - Descripción del problema
   - Pasos para reproducir
   - Logs relevantes
   - Entorno (OS, versiones)

### Quiero Contribuir

1. Leer [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md) para entender la arquitectura
2. Leer la documentación de la fase relevante
3. Crear una rama: `git checkout -b feature/mi-feature`
4. Hacer cambios
5. Ejecutar tests: `make test`
6. Ejecutar linters: `make lint`
7. Crear Pull Request

---

## 📝 Convenciones

### Commits

Seguimos [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: nueva funcionalidad
fix: corrección de bug
docs: cambios en documentación
style: formateo, punto y coma faltante, etc.
refactor: refactorización de código
test: agregar tests
chore: tareas de mantenimiento
```

### Branches

```
main           - Producción
develop        - Desarrollo
feature/*      - Nuevas funcionalidades
fix/*          - Correcciones
docs/*         - Documentación
```

---

## 🔗 Enlaces Externos

### Tecnologías Principales

- [Flask](https://flask.palletsprojects.com/)
- [React](https://react.dev/)
- [TypeScript](https://www.typescriptlang.org/)
- [Vite](https://vitejs.dev/)
- [TailwindCSS](https://tailwindcss.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Dash](https://dash.plotly.com/)

### Herramientas

- [Docker](https://docs.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Make](https://www.gnu.org/software/make/manual/make.html)
- [pytest](https://docs.pytest.org/)
- [React Query](https://tanstack.com/query/latest)
- [Zustand](https://github.com/pmndrs/zustand)

---

## 📊 Estructura de Archivos de Documentación

```
mining-analytics-platform/
├── DOCUMENTACION_INDICE.md          # 👈 ESTÁS AQUÍ
├── MAKEFILE_GUIDE.md                # Guía de comandos Make
├── FASE_0_PLANIFICACION.md          # Arquitectura y planificación
├── FASE_1_INFRAESTRUCTURA.md        # Docker, estructura
├── FASE_2_BACKEND_CORE.md           # Modelos, repositorios
├── FASE_3_FRONTEND.md               # React, TypeScript
├── README.md                        # Overview del proyecto
├── backend/
│   ├── FASE_2.1_DOCUMENTACION.md    # API REST
│   ├── API_REFERENCE.md             # Referencia de endpoints
│   └── tests/
│       └── README.md                # Guía de testing
└── .env.example                     # Variables de entorno
```

---

## 🎓 Recursos de Aprendizaje

### Para Nuevos en el Stack

**Backend (Flask + SQLAlchemy):**
- [Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)
- [SQLAlchemy Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)

**Frontend (React + TypeScript):**
- [React Docs](https://react.dev/learn)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [TailwindCSS Tutorial](https://tailwindcss.com/docs/utility-first)

**DevOps (Docker):**
- [Docker Getting Started](https://docs.docker.com/get-started/)
- [Docker Compose Tutorial](https://docs.docker.com/compose/gettingstarted/)

---

## ✅ Checklist de Onboarding

Para nuevos desarrolladores:

- [ ] Leer [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md) (este archivo)
- [ ] Leer [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md)
- [ ] Leer [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)
- [ ] Configurar entorno local (`make install-all`)
- [ ] Levantar proyecto (`make dev`)
- [ ] Acceder a frontend (http://localhost:3000)
- [ ] Login con `admin/admin`
- [ ] Explorar Dashboard, Process Data, Analytics
- [ ] Ejecutar tests (`make test`)
- [ ] Leer documentación de la fase en la que trabajarás
- [ ] Hacer tu primer commit de prueba

---

**Última actualización:** Fase 3 completada (Frontend React/TypeScript)  
**Próxima fase:** Fase 4 - Dashboards Dash
