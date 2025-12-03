# COMANDOS RÁPIDOS - Cheat Sheet

## 🚀 Para empezar

```bash
# Primera vez EVER
make setup-from-scratch

# Cada día
make dev
```

## 🔥 Más usados

```bash
make dev                    # Inicia todo
make status                 # Ver qué está corriendo
make docker-logs            # Ver logs
make db-reset               # Reset base de datos
make clean-all              # Limpiar todo
make help                   # Ver todos los comandos
```

## 🐳 Docker

```bash
make docker-rebuild-frontend    # Rebuild frontend (nuevas deps npm)
make docker-rebuild-backend     # Rebuild backend (nuevas deps pip)
make docker-rebuild-dash        # Rebuild Dash
make docker-rebuild-all         # Rebuild todo
make docker-down                # Parar todo
```

## 💾 Base de Datos

```bash
make db-init        # Crear tablas
make db-seed        # Insertar datos
make db-clean       # Borrar todo
make db-reset       # Reset completo (clean + init + seed)
make wait-for-db    # Espera a que PostgreSQL esté listo
```

## 🧪 Tests

```bash
make test               # Todos los tests
make test-backend       # Solo backend
make test-frontend      # Solo frontend
```

## 🧹 Limpieza

```bash
make clean              # Cache y temporales
make clean-all          # TODO (Docker, deps, DB)
make hard-reset         # = setup-from-scratch
```

## 📊 Info

```bash
make status     # Estado de servicios
make info       # URLs y info general
```

## 🎯 Casos de uso

### Agregué una dependencia npm
```bash
make docker-rebuild-frontend
```

### Agregué una dependencia Python
```bash
make docker-rebuild-backend
```

### El proyecto está roto
```bash
make clean-all
make setup-from-scratch
```

### Cambié el código pero no se refleja
```bash
# Ver HOT_RELOAD.md
# TL;DR: Ctrl + Shift + R en el navegador
```

## 🌐 URLs

| Servicio | URL |
|----------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:5000 |
| Dash Standalone | http://localhost:8050 |
| Dash Embedded | http://localhost:5000/dash/ |
| PostgreSQL | localhost:5476 |

## 🔐 Login

```
Admin:     admin / admin
Usuario:   user / user
```

---

📖 **Documentación completa:** [docs/MAKEFILE_GUIDE.md](docs/MAKEFILE_GUIDE.md)
