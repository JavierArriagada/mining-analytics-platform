# Guía de Configuración de Bases de Datos

Esta guía explica cómo configurar y cambiar entre diferentes bases de datos en la plataforma Mining Analytics.

## 📋 Tabla de Contenidos

- [Resumen de Arquitectura](#resumen-de-arquitectura)
- [Configuración Rápida](#configuración-rápida)
- [Configuraciones Detalladas](#configuraciones-detalladas)
  - [PostgreSQL con Docker](#postgresql-con-docker)
  - [PostgreSQL Local](#postgresql-local)
  - [SQLite](#sqlite)
  - [Microsoft SQL Server](#microsoft-sql-server)
- [Bases de Datos en la Nube](#bases-de-datos-en-la-nube)
- [Cambiar entre Bases de Datos](#cambiar-entre-bases-de-datos)
- [Troubleshooting](#troubleshooting)

---

## Resumen de Arquitectura

El sistema utiliza un **patrón Factory** para abstraer las conexiones a diferentes bases de datos:

```
app/__init__.py
    ├── DatabaseFactory.create_adapter(DATABASE_TYPE)
    │   ├── SQLiteAdapter
    │   ├── PostgresAdapter
    │   └── MSSQLAdapter
    └── SQLAlchemy (ORM)
```

**Archivos clave:**
- [app/database/factory.py](backend/app/database/factory.py) - Factory para crear adaptadores
- [app/database/postgresql_adapter.py](backend/app/database/postgresql_adapter.py) - Adaptador PostgreSQL
- [app/database/sqlite_adapter.py](backend/app/database/sqlite_adapter.py) - Adaptador SQLite
- [app/database/mssql_adapter.py](backend/app/database/mssql_adapter.py) - Adaptador MSSQL
- [app/config.py](backend/app/config.py) - Configuración de la aplicación

**Variables de entorno clave:**
- `DATABASE_TYPE`: Tipo de base de datos (sqlite, postgresql, mssql)
- `DATABASE_URL`: URL completa de conexión (tiene prioridad sobre otras variables)

---

## Configuración Rápida

### Opción 1: PostgreSQL con Docker (Recomendado para desarrollo)

```bash
# 1. Copia el archivo de ejemplo
cp .env.example .env

# 2. El .env.example ya está configurado para PostgreSQL con Docker
# No necesitas modificar nada

# 3. Levanta la base de datos
make dev-db

# 4. En otra terminal, levanta el backend
make dev-backend-docker

# 5. Inicializa la base de datos
make db-init

# 6. (Opcional) Carga datos de prueba
make db-seed
```

### Opción 2: SQLite (Sin Docker, desarrollo rápido)

```bash
# 1. Copia y modifica el .env
cp .env.example .env

# 2. Edita el .env y cambia:
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///data/mining.db

# 3. Ejecuta el backend localmente
cd backend
flask run
```

---

## Configuraciones Detalladas

### PostgreSQL con Docker

**Escenario:** Desarrollo usando `make dev-backend-docker` + `make dev-db`

**Configuración en `.env`:**
```bash
# Database Configuration
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics

# PostgreSQL - Docker
POSTGRES_HOST=db  # 'db' es el nombre del servicio en docker-compose
POSTGRES_PORT=5432
POSTGRES_DB=mining_analytics
POSTGRES_USER=mining_user
POSTGRES_PASSWORD=mining_pass
```

**Explicación:**
- `POSTGRES_HOST=db`: En Docker Compose, los servicios se comunican por nombre
- Puerto `5432`: Puerto interno de PostgreSQL en la red Docker
- El puerto `5476` está mapeado externamente (puedes conectarte desde tu máquina con `localhost:5476`)

**Servicios Docker:**
```yaml
# docker-compose.dev.yml
db:
  image: postgres:15-alpine
  ports:
    - "5476:5432"  # host:container
  environment:
    - POSTGRES_USER=mining_user
    - POSTGRES_PASSWORD=mining_pass
    - POSTGRES_DB=mining_analytics
```

**Comandos útiles:**
```bash
# Ver logs de la base de datos
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f db

# Conectarse a la base de datos con psql
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec db psql -U mining_user -d mining_analytics

# Ver estado de la base de datos
curl http://localhost:5000/api/health/db
```

---

### PostgreSQL Local

**Escenario:** PostgreSQL instalado en tu máquina (no Docker)

**Configuración en `.env`:**
```bash
DATABASE_TYPE=postgresql
# Si tu PostgreSQL local está en otro puerto, cámbialo aquí
DATABASE_URL=postgresql://mining_user:mining_pass@localhost:5432/mining_analytics

POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=mining_analytics
POSTGRES_USER=mining_user
POSTGRES_PASSWORD=mining_pass
```

**Si quieres conectarte al PostgreSQL de Docker desde tu máquina:**
```bash
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@localhost:5476/mining_analytics

POSTGRES_HOST=localhost
POSTGRES_PORT=5476  # Puerto mapeado desde Docker
POSTGRES_DB=mining_analytics
POSTGRES_USER=mining_user
POSTGRES_PASSWORD=mining_pass
```

**Setup PostgreSQL local:**
```bash
# 1. Instala PostgreSQL
# Ubuntu/Debian:
sudo apt install postgresql postgresql-contrib

# macOS:
brew install postgresql

# 2. Crea la base de datos y usuario
sudo -u postgres psql
CREATE DATABASE mining_analytics;
CREATE USER mining_user WITH PASSWORD 'mining_pass';
GRANT ALL PRIVILEGES ON DATABASE mining_analytics TO mining_user;
\q

# 3. Ejecuta el backend
cd backend
flask run
```

---

### SQLite

**Escenario:** Desarrollo rápido sin Docker

**Configuración en `.env`:**
```bash
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///data/mining.db
```

**Ventajas:**
- ✅ No requiere instalación adicional
- ✅ Ideal para desarrollo rápido
- ✅ Archivo único y portable

**Desventajas:**
- ❌ No apto para producción con múltiples usuarios
- ❌ Menor rendimiento con grandes volúmenes de datos

**Comandos útiles:**
```bash
# Ver la base de datos con sqlite3
sqlite3 backend/data/mining.db
.tables
.schema users
SELECT * FROM users;
.quit

# Borrar la base de datos
rm backend/data/mining.db
```

---

### Microsoft SQL Server

**Escenario:** Entorno corporativo con SQL Server

**Configuración en `.env`:**
```bash
DATABASE_TYPE=mssql
DATABASE_URL=mssql+pyodbc://sa:YourStrong@Passw0rd@localhost:1433/mining_analytics?driver=ODBC+Driver+17+for+SQL+Server

MSSQL_HOST=localhost
MSSQL_PORT=1433
MSSQL_DB=mining_analytics
MSSQL_USER=sa
MSSQL_PASSWORD=YourStrong@Passw0rd
```

**Dependencias adicionales:**
```bash
# Instala pyodbc
pip install pyodbc

# Instala ODBC Driver
# Ubuntu/Debian:
curl https://packages.microsoft.com/keys/microsoft.asc | sudo apt-key add -
curl https://packages.microsoft.com/config/ubuntu/$(lsb_release -rs)/prod.list | sudo tee /etc/apt/sources.list.d/mssql-release.list
sudo apt-get update
sudo ACCEPT_EULA=Y apt-get install -y msodbcsql17

# macOS:
brew tap microsoft/mssql-release https://github.com/Microsoft/homebrew-mssql-release
brew install msodbcsql17
```

**SQL Server con Docker:**
```bash
# Agregar al docker-compose.dev.yml
mssql:
  image: mcr.microsoft.com/mssql/server:2022-latest
  ports:
    - "1433:1433"
  environment:
    - ACCEPT_EULA=Y
    - SA_PASSWORD=YourStrong@Passw0rd
    - MSSQL_PID=Developer
  volumes:
    - mssql_data:/var/opt/mssql
```

---

## Bases de Datos en la Nube

### AWS RDS (PostgreSQL)

```bash
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://admin:password@mydb.123456789.us-east-1.rds.amazonaws.com:5432/mining_analytics

POSTGRES_HOST=mydb.123456789.us-east-1.rds.amazonaws.com
POSTGRES_PORT=5432
POSTGRES_DB=mining_analytics
POSTGRES_USER=admin
POSTGRES_PASSWORD=password
```

**Configuración SSL (recomendado):**
```bash
DATABASE_URL=postgresql://admin:password@mydb.rds.amazonaws.com:5432/mining_analytics?sslmode=require
```

### Google Cloud SQL (PostgreSQL)

```bash
DATABASE_TYPE=postgresql
# Usando Cloud SQL Proxy
DATABASE_URL=postgresql://postgres:password@127.0.0.1:5432/mining_analytics

# O usando IP pública
DATABASE_URL=postgresql://postgres:password@34.123.45.67:5432/mining_analytics
```

### Azure Database for PostgreSQL

```bash
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://adminuser@servername:password@servername.postgres.database.azure.com:5432/mining_analytics?sslmode=require

POSTGRES_HOST=servername.postgres.database.azure.com
POSTGRES_PORT=5432
POSTGRES_DB=mining_analytics
POSTGRES_USER=adminuser@servername
POSTGRES_PASSWORD=password
```

### Heroku Postgres

```bash
DATABASE_TYPE=postgresql
# Heroku proporciona DATABASE_URL automáticamente
DATABASE_URL=postgres://user:password@host:5432/dbname
```

---

## Cambiar entre Bases de Datos

### Durante el desarrollo

**1. Detén los servicios actuales:**
```bash
make docker-down
# O si ejecutas localmente, detén el servidor Flask (Ctrl+C)
```

**2. Modifica el archivo `.env`:**
```bash
# Para cambiar a PostgreSQL
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics

# Para cambiar a SQLite
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///data/mining.db

# Para cambiar a MSSQL
DATABASE_TYPE=mssql
DATABASE_URL=mssql+pyodbc://sa:password@localhost:1433/mining_analytics?driver=ODBC+Driver+17+for+SQL+Server
```

**3. Limpia la base de datos anterior (opcional):**
```bash
# SQLite
rm backend/data/mining.db

# PostgreSQL Docker
docker-compose -f docker-compose.yml -f docker-compose.dev.yml down -v
# El flag -v elimina los volúmenes (datos persistidos)
```

**4. Levanta los servicios con la nueva configuración:**
```bash
# Con Docker
make dev-db
make dev-backend-docker

# O localmente
cd backend
flask run
```

**5. Inicializa la nueva base de datos:**
```bash
make db-init
make db-seed  # Opcional: datos de prueba
```

### En producción

**⚠️ IMPORTANTE:** Cambiar de base de datos en producción requiere migración de datos.

**Proceso recomendado:**

1. **Backup de datos actuales:**
```bash
# PostgreSQL
pg_dump -h localhost -U mining_user -d mining_analytics > backup.sql

# SQLite
sqlite3 backend/data/mining.db .dump > backup.sql
```

2. **Configura la nueva base de datos:**
```bash
# Edita .env con las nuevas credenciales
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://user:pass@newhost:5432/newdb
```

3. **Inicializa el schema:**
```bash
flask init-db
```

4. **Migra los datos:**
```bash
# PostgreSQL a PostgreSQL
psql -h newhost -U user -d newdb < backup.sql

# SQLite a PostgreSQL (requiere herramientas adicionales)
pgloader sqlite://backend/data/mining.db postgresql://user:pass@host:5432/newdb
```

5. **Verifica la conexión:**
```bash
curl http://localhost:5000/api/health/db
```

---

## Troubleshooting

### Problema: Backend se conecta a SQLite en lugar de PostgreSQL

**Causa:** El archivo `.env` no existe o tiene configuración incorrecta.

**Solución:**
```bash
# 1. Verifica que existe el archivo .env
ls -la .env

# 2. Si no existe, créalo desde .env.example
cp .env.example .env

# 3. Verifica el contenido
cat .env | grep DATABASE

# 4. Debe mostrar:
# DATABASE_TYPE=postgresql
# DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics
```

### Problema: "Connection refused" al conectar a PostgreSQL

**Causa:** La base de datos no está corriendo o el host es incorrecto.

**Solución:**
```bash
# 1. Verifica que el contenedor de PostgreSQL está corriendo
docker ps | grep postgres

# 2. Si no está corriendo, levántalo
make dev-db

# 3. Verifica los logs
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs db

# 4. Si ejecutas backend fuera de Docker, usa localhost:5476
DATABASE_URL=postgresql://mining_user:mining_pass@localhost:5476/mining_analytics
```

### Problema: Variables de entorno no se cargan

**Causa:** El archivo `.env` no está en el directorio correcto o no se está cargando.

**Solución:**
```bash
# 1. Verifica la ubicación del .env
# Debe estar en la raíz del proyecto:
# mining-analytics-platform/.env

# 2. Verifica que python-dotenv está instalado
pip install python-dotenv

# 3. Fuerza la recarga reiniciando el backend
make docker-down
make dev-backend-docker
```

### Problema: "Table doesn't exist" después de cambiar de base de datos

**Causa:** El schema no se ha inicializado en la nueva base de datos.

**Solución:**
```bash
# Inicializa el schema
make db-init

# O manualmente
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask init-db
```

### Problema: Credenciales incorrectas de PostgreSQL

**Solución:**
```bash
# 1. Verifica las credenciales en docker-compose.dev.yml
cat docker-compose.dev.yml | grep -A 5 "db:"

# 2. Deben coincidir con las del .env:
# POSTGRES_USER=mining_user
# POSTGRES_PASSWORD=mining_pass
# POSTGRES_DB=mining_analytics

# 3. Si las cambiaste, elimina el volumen y recréalo
make docker-down
docker volume rm mining-analytics-platform_postgres_data
make dev-db
```

### Verificar conexión actual

```bash
# Endpoint de health check
curl http://localhost:5000/api/health/db

# Debe retornar:
# {
#   "success": true,
#   "data": {
#     "db_type": "postgresql",  # o "sqlite" o "mssql"
#     "status": "connected"
#   }
# }
```

---

## Comandos de Referencia Rápida

```bash
# Desarrollo con Docker (PostgreSQL)
make dev-db                    # Levanta PostgreSQL
make dev-backend-docker        # Levanta Backend
make db-init                   # Inicializa schema
make db-seed                   # Carga datos de prueba
make db-reset                  # Reinicia DB completamente

# Desarrollo local (SQLite)
cd backend
flask run                      # Ejecuta backend
flask init-db                  # Inicializa schema
flask seed-db                  # Carga datos de prueba

# Ver estado
curl http://localhost:5000/api/health/db
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs -f db

# Limpiar
make docker-down               # Detiene contenedores
make docker-down -v            # Detiene y elimina volúmenes
rm backend/data/mining.db      # Elimina SQLite
```

---

## Recursos Adicionales

- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)

---

**Última actualización:** 2025-12-02
