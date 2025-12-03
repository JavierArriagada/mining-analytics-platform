# Solución Rápida: Conectar Backend con PostgreSQL

## ✅ Cambios Realizados

### 1. Actualizado `.env.example`
El archivo ahora está configurado por defecto para usar PostgreSQL con Docker:
```bash
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics
```

### 2. Creado archivo `.env`
Se ha creado el archivo `.env` desde `.env.example` con la configuración correcta.

### 3. Creada documentación completa
El archivo [DATABASE_SETUP.md](DATABASE_SETUP.md) contiene toda la información sobre:
- Cómo cambiar entre bases de datos
- Configuración para Docker, local, y nube
- Troubleshooting
- Comandos de referencia

---

## 🚀 Pasos para Verificar la Conexión

### Paso 1: Detén los contenedores actuales
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml down
```

### Paso 2: Levanta la base de datos PostgreSQL
```bash
# Opción A: Usando make (si está disponible)
make dev-db

# Opción B: Usando docker-compose directamente
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up db
```

**Espera a ver este mensaje en los logs:**
```
database system is ready to accept connections
```

### Paso 3: Levanta el backend (en otra terminal)
```bash
# Opción A: Usando make
make dev-backend-docker

# Opción B: Usando docker-compose directamente
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up backend
```

### Paso 4: Verifica la conexión
```bash
curl http://localhost:5000/api/health/db
```

**Respuesta esperada:**
```json
{
  "success": true,
  "data": {
    "db_type": "postgresql",  ← Debe decir "postgresql" no "sqlite"
    "status": "connected"
  },
  "meta": {
    "request_id": "...",
    "timestamp": "..."
  }
}
```

### Paso 5: Inicializa la base de datos (primera vez)
```bash
# Opción A: Usando make
make db-init
make db-seed  # Opcional: carga datos de prueba

# Opción B: Usando docker-compose directamente
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask init-db
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask seed-db
```

---

## 🔍 ¿Por qué se conectaba a SQLite?

El problema tenía dos causas:

1. **El archivo `.env` no existía** o tenía configuración de SQLite
2. **Faltaba `DATABASE_TYPE` en `docker-compose.dev.yml`** - Solo estaba definida `DATABASE_URL` pero no `DATABASE_TYPE`

El código lee `DATABASE_TYPE` para crear el adaptador correcto:
```python
# backend/app/config.py
DATABASE_TYPE = os.environ.get('DATABASE_TYPE', 'sqlite')  # ← Default era 'sqlite'
```

**Solución aplicada:**
- ✅ Agregado `DATABASE_TYPE=postgresql` al `docker-compose.dev.yml`
- ✅ Creado archivo `.env` con la configuración correcta
- ✅ Mejorado el endpoint `/api/health/db` con información de debug

---

## 🔄 Cómo Cambiar de Base de Datos en el Futuro

### Para usar SQLite (desarrollo rápido sin Docker):
```bash
# Edita .env
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///data/mining.db
```

### Para usar PostgreSQL local (sin Docker):
```bash
# Edita .env
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@localhost:5476/mining_analytics
```

### Para usar PostgreSQL en la nube (AWS RDS, Google Cloud SQL, etc.):
```bash
# Edita .env
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://user:password@your-cloud-db.amazonaws.com:5432/mining_analytics
```

**Ver más opciones en:** [DATABASE_SETUP.md](DATABASE_SETUP.md)

---

## 🐛 Troubleshooting

### Si sigue conectándose a SQLite:
```bash
# 1. Verifica que el archivo .env existe
ls -la .env

# 2. Verifica su contenido
cat .env | grep DATABASE

# 3. Reinicia los contenedores
docker-compose -f docker-compose.yml -f docker-compose.dev.yml down
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up backend db
```

### Si hay error de conexión:
```bash
# 1. Verifica que PostgreSQL está corriendo
docker ps | grep postgres

# 2. Verifica los logs
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs db

# 3. Verifica las credenciales en .env coinciden con docker-compose.dev.yml
```

### Si las tablas no existen:
```bash
# Inicializa el schema
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask init-db
```

---

## 📚 Documentación Completa

Para más detalles, consulta:
- [DATABASE_SETUP.md](DATABASE_SETUP.md) - Guía completa de configuración de bases de datos
- [backend/README.md](backend/README.md) - Documentación del backend
- [.env.example](.env.example) - Archivo de ejemplo con todas las opciones

---

**Última actualización:** 2025-12-02
