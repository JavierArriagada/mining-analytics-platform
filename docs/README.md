# Documentación - Mining Analytics Platform

Esta carpeta contiene toda la documentación del proyecto organizada por fases y temas.

## 📖 Índice Principal

**Empieza aquí:** [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md)

## 📂 Estructura de Documentación

### Documentación por Fase

| Fase | Archivo | Descripción |
|------|---------|-------------|
| **Fase 0** | [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md) | Arquitectura general, decisiones tecnológicas, plan maestro |
| **Fase 1** | [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md) | Docker, estructura de carpetas, configuración inicial |
| **Fase 2** | [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md) | Modelos, repositorios, database factory, CLI |
| **Fase 2.1** | [../backend/FASE_2.1_DOCUMENTACION.md](../backend/FASE_2.1_DOCUMENTACION.md) | API REST, servicios, schemas, paginación |
| **Fase 3** | [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md) | React, TypeScript, componentes, estado, integración API |

### Guías de Referencia

| Guía | Archivo | Descripción |
|------|---------|-------------|
| **Comandos Make** | [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md) | Todos los comandos disponibles con ejemplos |
| **Base de Datos** | [DATABASE_SETUP.md](DATABASE_SETUP.md) | Configuración PostgreSQL, SQLite, MSSQL, Cloud |
| **Quick Fix** | [QUICK_FIX.md](QUICK_FIX.md) | Soluciones rápidas a problemas comunes |
| **API Reference** | [../backend/API_REFERENCE.md](../backend/API_REFERENCE.md) | Endpoints, request/response, ejemplos |
| **Testing** | [../backend/tests/README.md](../backend/tests/README.md) | Guía de testing |

### Otros Documentos

| Documento | Archivo | Descripción |
|-----------|---------|-------------|
| **Commit Fase 3** | [COMMIT_FASE_3.md](COMMIT_FASE_3.md) | Mensaje de commit convencional para Fase 3 |

## 🚀 Inicio Rápido

### Para Nuevos Desarrolladores

1. Lee el [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md)
2. Revisa la [Guía de Comandos Make](MAKEFILE_GUIDE.md)
3. Sigue el setup inicial en el [README principal](../README.md)

### Para Consultas Rápidas

- **Comandos:** [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md)
- **API:** [../backend/API_REFERENCE.md](../backend/API_REFERENCE.md)
- **Arquitectura:** [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)
- **Frontend:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md)
- **Backend:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md)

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
- **Comandos Make:** [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md)
- **Desarrollo local:** [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#desarrollo-local-sin-docker)
- **Docker:** [MAKEFILE_GUIDE.md](MAKEFILE_GUIDE.md#desarrollo-con-docker)

### Backend

- **Modelos:** [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md#modelos-sqlalchemy)
- **API Endpoints:** [../backend/API_REFERENCE.md](../backend/API_REFERENCE.md)
- **Servicios:** [../backend/FASE_2.1_DOCUMENTACION.md](../backend/FASE_2.1_DOCUMENTACION.md#servicios)
- **Base de datos:** [DATABASE_SETUP.md](DATABASE_SETUP.md)

### Frontend

- **Componentes:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#componentes-principales)
- **Estado:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#gestión-de-estado)
- **Routing:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#rutas-y-navegación)
- **API Integration:** [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md#integración-con-api)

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

Si tienes preguntas:

1. Revisa la documentación relevante
2. Consulta [QUICK_FIX.md](QUICK_FIX.md) para problemas comunes
3. Revisa el [DOCUMENTACION_INDICE.md](DOCUMENTACION_INDICE.md) para encontrar la guía apropiada

## 🔗 Enlaces Útiles

- [README Principal](../README.md)
- [Backend README](../backend/README.md)
- [Frontend Package.json](../frontend/package.json)
- [Docker Compose](../docker-compose.yml)

---

**Última actualización:** Fase 3 completada (Frontend React/TypeScript)  
**Próxima fase:** Fase 4 - Dashboards Dash
