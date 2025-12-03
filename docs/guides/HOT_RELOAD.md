# HOT-RELOAD Y ACTUALIZACIÓN DE CÓDIGO

Este documento explica cómo funciona el hot-reload (recarga automática) en cada parte del proyecto y qué hacer cuando los cambios no se reflejan.

## 🔥 Frontend React (Vite)

### ✅ Hot-Reload Automático

El frontend usa **Vite** que tiene hot-reload integrado. Los cambios se reflejan automáticamente en:

- ✅ Componentes React (`.tsx`, `.ts`)
- ✅ Estilos CSS
- ✅ Archivos de configuración (con restart del servidor)

### 📁 Cómo funciona

Cuando ejecutas en Docker con `make dev`:
- El código en `frontend/src` está montado como volumen
- Vite detecta cambios y recarga el navegador automáticamente
- **NO necesitas reconstruir la imagen** para cambios de código

### ⚠️ Cuándo SÍ necesitas reconstruir

Reconstruye la imagen Docker cuando:
```bash
# Agregaste/cambiaste dependencias en package.json
make docker-rebuild-frontend

# O si prefieres comando directo:
cd frontend && npm install  # Si trabajas localmente
```

### 🐛 Si los cambios NO se reflejan

1. **Verifica que el volumen esté montado**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml config | grep volumes -A 5
   ```

2. **Limpia cache de Vite**:
   ```bash
   cd frontend
   rm -rf node_modules/.vite
   ```

3. **Reinicia el contenedor**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml restart frontend
   ```

4. **Hard refresh en el navegador**:
   - Chrome/Firefox: `Ctrl + Shift + R` (Windows/Linux)
   - Mac: `Cmd + Shift + R`

---

## 🐍 Backend Flask

### ✅ Hot-Reload Automático

Flask usa el flag `--reload` de Gunicorn en desarrollo:

- ✅ Archivos Python (`.py`)
- ✅ Cambios en rutas/blueprints
- ✅ Cambios en servicios y modelos

### 📁 Cómo funciona

```yaml
# docker-compose.dev.yml
command: gunicorn --bind 0.0.0.0:5000 --reload --workers 1 "app:create_app()"
```

### ⚠️ Cuándo SÍ necesitas reconstruir

```bash
# Agregaste dependencias en requirements.txt
make docker-rebuild-backend

# Cambios en la estructura de la base de datos
make db-reset
```

### 🐛 Si los cambios NO se reflejan

1. **Verifica logs del backend**:
   ```bash
   make docker-logs | grep backend
   ```

2. **Reinicia el contenedor**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml restart backend
   ```

3. **Verifica que el archivo esté en el volumen**:
   ```bash
   docker exec -it mining-analytics-platform-backend-1 ls -la /app/app/
   ```

---

## 📊 Dash App

### ✅ Hot-Reload Automático

Dash tiene hot-reload integrado cuando `debug=True`:

- ✅ Layouts (`.py`)
- ✅ Callbacks
- ✅ Componentes
- ✅ Assets (CSS, JS) en `app/assets/`

### 📁 Cómo funciona

```python
# dash-app/app/config.py
DEBUG = os.getenv('DASH_DEBUG', 'False').lower() == 'true'

# dash-app/app/main.py
app.run_server(debug=Config.DEBUG, host=Config.HOST, port=Config.PORT)
```

### ⚠️ Cuándo SÍ necesitas reconstruir

```bash
# Agregaste dependencias en dash-app/requirements.txt
make docker-rebuild-dash
```

### 🐛 Si los cambios NO se reflejan

1. **Verifica que DASH_DEBUG=True en .env**:
   ```bash
   # .env
   DASH_DEBUG=True
   ```

2. **Reinicia el contenedor**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml restart dash
   ```

3. **Limpia cache del navegador** (Dash usa cache agresivo):
   ```bash
   # En el navegador, abre DevTools y:
   # - Network tab > Disable cache (checkbox)
   # - Hard refresh: Ctrl + Shift + R
   ```

---

## 🔄 Flujo de Trabajo Recomendado

### Para desarrollo activo:

```bash
# 1. Inicia todo
make dev

# 2. Trabaja normalmente en tu IDE
# Los cambios en .tsx, .ts, .py, .css se reflejan automáticamente

# 3. Si agregaste dependencias:
make docker-rebuild-frontend  # Si package.json cambió
make docker-rebuild-backend   # Si requirements.txt cambió
make docker-rebuild-dash      # Si dash-app/requirements.txt cambió
```

### Si algo no funciona:

```bash
# Opción 1: Reinicio suave
docker-compose -f docker-compose.yml -f docker-compose.dev.yml restart

# Opción 2: Reinicio completo
make dev  # Detiene y reinicia todo

# Opción 3: Nuclear (cuando todo falla)
make clean-all
make setup-from-scratch
```

---

## 📝 Checklist de Hot-Reload

Usa esto cuando los cambios no se reflejan:

- [ ] ¿El contenedor está corriendo? (`docker ps`)
- [ ] ¿El volumen está montado? (`docker inspect <container>`)
- [ ] ¿Hay errores en los logs? (`make docker-logs`)
- [ ] ¿Limpiaste cache del navegador? (Hard refresh)
- [ ] ¿Es un cambio en dependencias? (Reconstruye imagen)
- [ ] ¿Reiniciaste el contenedor? (`docker-compose restart`)

---

## 🎯 Resumen Rápido

| Cambio | Frontend | Backend | Dash | Acción |
|--------|----------|---------|------|--------|
| Código (.tsx, .py) | ✅ Auto | ✅ Auto | ✅ Auto | Ninguna |
| Estilos (.css) | ✅ Auto | N/A | ✅ Auto | Ninguna |
| Dependencias | ❌ | ❌ | ❌ | `make docker-rebuild-*` |
| Modelos DB | N/A | ❌ | N/A | `make db-reset` |
| Variables entorno | ❌ | ❌ | ❌ | `make dev` (restart) |

**Leyenda:**
- ✅ Auto = Se recarga automáticamente
- ❌ = Requiere acción manual
- N/A = No aplica
