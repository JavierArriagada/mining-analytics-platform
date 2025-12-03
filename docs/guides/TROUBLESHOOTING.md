# Guía de Solución de Problemas

## Problemas Comunes y Soluciones

### 1. Error de conexión a PostgreSQL durante `setup-from-scratch`

**Síntoma:**
```
psycopg2.OperationalError: connection to server at "db" (172.25.0.4), port 5432 failed: Connection refused
```

**Causa:**
La base de datos PostgreSQL no está completamente lista cuando se intenta inicializar. El contenedor puede estar corriendo pero el servicio PostgreSQL aún no acepta conexiones.

**Solución:**
Este problema ha sido resuelto mediante:

1. **Health Check en Docker Compose**: Se agregó un health check a PostgreSQL que verifica cada 5 segundos si el servicio está listo.
2. **Comando `wait-for-db`**: Nuevo comando en el Makefile que espera activamente a que PostgreSQL esté listo antes de continuar.
3. **Dependencias entre servicios**: Los servicios backend y dash ahora esperan explícitamente a que la base de datos pase su health check.

**Si aún tienes el error:**
```bash
# Detén todos los servicios
make docker-down

# Inicia solo la base de datos y espera
make docker-db-up
make wait-for-db

# Luego inicia los demás servicios
make docker-up

# Finalmente, inicializa la base de datos
make db-reset
```

### 2. Frontend no se actualiza después de cambiar `package.json`

**Síntoma:**
Los cambios en las dependencias del frontend no se reflejan.

**Solución:**
```bash
make docker-rebuild-frontend
```

### 3. Backend no reconoce nuevas dependencias Python

**Síntoma:**
`ModuleNotFoundError` para paquetes que acabas de agregar a `requirements.txt`.

**Solución:**
```bash
make docker-rebuild-backend
```

### 4. La base de datos tiene datos corruptos o inconsistentes

**Síntoma:**
Errores de integridad, foreign keys, o datos que no cargan correctamente.

**Solución:**
```bash
# Reset completo de la base de datos
make db-reset

# Si eso no funciona, reset completo del proyecto
make clean-all
make setup-from-scratch
```

### 5. Docker usa demasiado espacio en disco

**Síntoma:**
Docker está usando muchos GB de espacio.

**Solución:**
```bash
# ⚠️ ADVERTENCIA: Esto eliminará TODOS los recursos Docker no utilizados
make docker-prune
```

### 6. Errores después de cambiar código de inicialización de DB

**Síntoma:**
Los comandos flask (init-db, seed-db, reset-db) fallan.

**Solución:**
```bash
# Reconstruir el backend para que tome los cambios
make docker-rebuild-backend

# Luego reiniciar la base de datos
make db-reset
```

### 7. Los servicios no inician correctamente

**Síntoma:**
Al ejecutar `make dev`, algunos servicios no inician o fallan.

**Solución:**
```bash
# Ver logs para identificar el problema
make docker-logs

# Ver estado de los servicios
make status

# Si es necesario, hacer un reset completo
make clean-all
make setup-from-scratch
```

## Comandos de Diagnóstico

```bash
# Ver estado de todos los servicios
make status

# Ver logs en tiempo real
make docker-logs

# Verificar que PostgreSQL está listo
make wait-for-db

# Ver información del proyecto
make info
```

## Mejores Prácticas

1. **Siempre usa `wait-for-db` antes de operaciones de DB**: Si ejecutas comandos de base de datos manualmente, asegúrate de que PostgreSQL esté listo primero.

2. **Rebuild después de cambios en dependencias**: Cada vez que cambies `package.json`, `requirements.txt`, o archivos de configuración de Docker, ejecuta el comando `docker-rebuild-*` correspondiente.

3. **Usa `clean-all` cuando tengas dudas**: Si tienes problemas extraños que no puedes resolver, `make clean-all && make setup-from-scratch` es tu mejor amigo.

4. **Revisa los logs**: Antes de preguntar por ayuda, ejecuta `make docker-logs` para ver qué está pasando realmente.

## Estructura de Health Checks

El proyecto ahora incluye health checks automáticos:

```yaml
# PostgreSQL health check
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U mining_user -d mining_analytics"]
  interval: 5s
  timeout: 5s
  retries: 5
```

Los servicios backend y dash esperan automáticamente a que PostgreSQL pase su health check antes de iniciar:

```yaml
depends_on:
  db:
    condition: service_healthy
```

Esto garantiza que nunca intentes conectarte a la base de datos antes de que esté lista.
