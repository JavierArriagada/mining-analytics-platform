# Documentación - Mining Analytics Platform

Esta carpeta contiene toda la documentación del proyecto organizada por componentes y temas.

## 📖 Índice Principal

**Empieza aquí:** [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md)

## 📂 Estructura de Documentación

### 📋 Documentación por Fase

| Fase | Archivo | Descripción |
|------|---------|-------------|
| **Fase 0** | [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md) | Arquitectura general, decisiones tecnológicas, plan maestro |
| **Fase 1** | [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md) | Docker, estructura de carpetas, configuración inicial |
| **Fase 2** | [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md) | Modelos, repositorios, database factory, CLI |
| **Fase 3** | [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md) | React, TypeScript, componentes, estado, integración API |

### 🔧 Documentación por Componente

#### Backend (Flask API)
**Carpeta:** `docs/backend/`

| Documento | Descripción |
|-----------|-------------|
| [README.md](backend/README.md) | Guía principal del backend |
| [API_REFERENCE.md](backend/API_REFERENCE.md) | Referencia rápida de endpoints |
| [FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md) | Documentación completa de API y servicios |
| [TESTING.md](backend/TESTING.md) | Guía de testing del backend |

#### Frontend (React/TypeScript)
**Carpeta:** `docs/frontend/`

| Documento | Descripción |
|-----------|-------------|
| [README.md](frontend/README.md) | Guía principal del frontend |
| [TESTING.md](frontend/TESTING.md) | Guía completa de testing con Vitest |

#### Dash App
**Carpeta:** `docs/dash-app/`

| Documento | Descripción |
|-----------|-------------|
| [README.md](dash-app/README.md) | Guía de la aplicación Dash |

#### Base de Datos
**Carpeta:** `docs/database/`

| Documento | Descripción |
|-----------|-------------|
| [DATABASE_SETUP.md](database/DATABASE_SETUP.md) | Configuración de base de datos |

### 📖 Guías y Referencias

**Carpeta:** `docs/guides/`

| Guía | Descripción |
|------|-------------|
| [QUICK_REFERENCE.md](guides/QUICK_REFERENCE.md) | Referencia rápida de comandos |
| [MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md) | Todos los comandos Make disponibles |
| [TROUBLESHOOTING.md](guides/TROUBLESHOOTING.md) | Solución de problemas comunes |
| [HOT_RELOAD.md](guides/HOT_RELOAD.md) | Configuración de hot reload |
| [NODE_22_UPGRADE.md](guides/NODE_22_UPGRADE.md) | Actualización a Node.js 22 para Vite 7 |
| [CHANGELOG_FIXES.md](guides/CHANGELOG_FIXES.md) | Registro de correcciones |
| [VERIFICACION.md](guides/VERIFICACION.md) | Checklist de verificación |

### 🧪 Testing

**Carpeta:** `docs/testing/`

| Documento | Descripción |
|-----------|-------------|
| [TESTING_GUIDE.md](testing/TESTING_GUIDE.md) | Guía general de testing |

Ver también:
- Backend: [backend/TESTING.md](backend/TESTING.md)
- Frontend: [frontend/TESTING.md](frontend/TESTING.md)

## 🚀 Inicio Rápido

### Para Nuevos Desarrolladores

1. Lee el [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md)
2. Revisa la [Guía de Comandos Make](guides/MAKEFILE_GUIDE.md)
3. Consulta la [Quick Reference](guides/QUICK_REFERENCE.md)
4. Sigue el setup inicial en el [README principal](../README.md)

### Para Consultas Rápidas

- **Comandos:** [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)
- **API:** [backend/API_REFERENCE.md](backend/API_REFERENCE.md)
- **Arquitectura:** [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)
- **Frontend:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md)
- **Backend:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md)
- **Base de Datos:** [database/DATABASE_SETUP.md](database/DATABASE_SETUP.md)
- **Testing:** [testing/TESTING_GUIDE.md](testing/TESTING_GUIDE.md)

## 📊 Estado del Proyecto

### ✅ Fases Completadas

- [x] Fase 0: Planificación y Arquitectura
- [x] Fase 1: Infraestructura Base
- [x] Fase 2: Backend Core
- [x] Fase 2.1: API REST y Servicios
- [x] Fase 3: Frontend React/TypeScript

### 🚧 Próximas Fases

- [ ] Fase 4: Dashboards Dash
- [ ] Fase 5: Módulo Pandas (Demo)
- [ ] Fase 6: Autenticación y Autorización
- [ ] Fase 7: Docker y CI/CD
- [ ] Fase 8: Testing y Documentación Final

## 🔍 Búsqueda por Tema

### Desarrollo

- **Setup inicial:** [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md#setup-inicial)
- **Comandos Make:** [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)
- **Quick Reference:** [guides/QUICK_REFERENCE.md](guides/QUICK_REFERENCE.md)
- **Hot Reload:** [guides/HOT_RELOAD.md](guides/HOT_RELOAD.md)

### Backend

- **Guía Principal:** [backend/README.md](backend/README.md)
- **Modelos:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md#modelos-sqlalchemy)
- **API Endpoints:** [backend/API_REFERENCE.md](backend/API_REFERENCE.md)
- **Servicios:** [backend/FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md)
- **Testing:** [backend/TESTING.md](backend/TESTING.md)

### Frontend

- **Guía Principal:** [frontend/README.md](frontend/README.md)
- **Componentes:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#componentes-principales)
- **Estado:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#gestión-de-estado)
- **Routing:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#rutas-y-navegación)
- **API Integration:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#integración-con-api)
- **Testing:** [frontend/TESTING.md](frontend/TESTING.md)

### Dash App

- **Guía Principal:** [dash-app/README.md](dash-app/README.md)
- **Componentes:** [dash-app/README.md](dash-app/README.md#componentes-principales)
- **Integración API:** [dash-app/README.md](dash-app/README.md#integración-con-backend)

### Base de Datos

- **Setup:** [database/DATABASE_SETUP.md](database/DATABASE_SETUP.md)
- **Modelos:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md#modelos-sqlalchemy)

### Infraestructura

- **Docker:** [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md)
- **Estructura:** [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md#estructura-de-carpetas)
- **Variables de entorno:** [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md#variables-de-entorno)

## 📝 Convenciones

### Commits

Seguimos [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: nueva funcionalidad
fix: corrección de bug
docs: cambios en documentación
style: formateo
refactor: refactorización
test: agregar tests
chore: tareas de mantenimiento
```

Ver ejemplo completo en [COMMIT_FASE_3.md](COMMIT_FASE_3.md)

### Documentación

- Usar Markdown con GitHub Flavored Markdown
- Incluir tabla de contenidos en documentos largos
- Usar emojis para mejorar legibilidad
- Cross-references entre documentos
- Ejemplos de código con syntax highlighting

## 🆘 Soporte

Si tienes preguntas o problemas:

1. Revisa [guides/TROUBLESHOOTING.md](guides/TROUBLESHOOTING.md) para problemas comunes
2. Consulta [guides/QUICK_REFERENCE.md](guides/QUICK_REFERENCE.md) para comandos rápidos
3. Revisa la documentación relevante según el componente
4. Consulta [guides/VERIFICACION.md](guides/VERIFICACION.md) para checklists
5. Revisa el [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md) para encontrar la guía apropiada

## 🔗 Enlaces Útiles

- [README Principal](../README.md)
- [Backend README](../backend/README.md)
- [Frontend Package.json](../frontend/package.json)
- [Docker Compose](../docker-compose.yml)

---

**Última actualización:** Fase 3 completada (Frontend React/TypeScript)  
**Próxima fase:** Fase 4 - Dashboards Dash
