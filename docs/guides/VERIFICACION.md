# Checklist de Verificación - Mining Analytics Platform

**Versión:** 1.0
**Fecha:** 2025-12-03
**Propósito:** Verificar que todas las correcciones aplicadas funcionan correctamente

---

## 📋 Pre-requisitos

Antes de comenzar la verificación, asegúrate de tener:

- [ ] Docker Desktop instalado y corriendo
- [ ] Node.js v22.12+ instalado (requerido por Vite 7)
- [ ] Python 3.10+ instalado
- [ ] Make instalado (incluido en WSL2 o Git Bash en Windows)
- [ ] Git instalado

---

## 🔍 Verificación Paso a Paso

### PASO 1: Verificar Makefile - Sin Warnings ✓

**Objetivo:** Confirmar que no hay warnings de targets duplicados

**Comandos:**
```bash
cd /mnt/c/Users/jarriagada/OneDrive\ -\ sgscm.cl/Escritorio/Dash/mining-analytics-platform
make help 2>&1 | tee /tmp/make-help.log
grep -c "warning" /tmp/make-help.log
```

**Resultado Esperado:**
```
0
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (resultado = 0)
- [ ] ❌ Falla (especificar warnings encontrados):

**Notas:**
_____________________________________________

---

### PASO 2: Verificar clean-all - Sin Errores ✓

**Objetivo:** Confirmar que `clean-all` funciona incluso sin imágenes Docker

**Comandos:**
```bash
# Primero, asegurémonos de que no hay imágenes para forzar el caso de error anterior
docker images | grep mining-analytics | awk '{print $3}' | xargs -r docker rmi -f 2>/dev/null || true

# Ahora ejecutar clean-all
make clean-all 2>&1 | tee /tmp/clean-all.log
echo $?  # Debe ser 0 (éxito)
```

**Resultado Esperado:**
```
✅ Limpieza completa!
0
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (sin errores, exit code = 0)
- [ ] ❌ Falla (especificar error):

**Notas:**
_____________________________________________

---

### PASO 3: Verificar Frontend - Paquetes Actualizados ✓

**Objetivo:** Confirmar que no hay warnings de paquetes deprecados

**Comandos:**
```bash
cd frontend
rm -rf node_modules package-lock.json

# Instalar y contar warnings deprecados
npm install 2>&1 | tee /tmp/npm-install.log
grep -c "deprecated" /tmp/npm-install.log
```

**Resultado Esperado:**
```
0 o número muy bajo (< 5 warnings de dependencias transitivas es aceptable)
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (0-5 warnings deprecados)
- [ ] ⚠️  Aceptable (6-10 warnings, revisar si son transitivos)
- [ ] ❌ Falla (>10 warnings o warnings en paquetes directos)

**Lista de warnings encontrados:**
_____________________________________________

**Versiones instaladas (verificar):**
```bash
npm list eslint vite vitest jsdom --depth=0
```

Esperado:
- eslint@9.x.x
- vite@5.x.x
- vitest@1.x.x
- jsdom@24.x.x

Obtenido:
_____________________________________________

---

### PASO 4: Verificar Dash App - Sin Conflictos Python ✓

**Objetivo:** Confirmar que todas las dependencias se instalan sin conflictos

**Comandos:**
```bash
cd ../dash-app

# Crear virtualenv limpio
python -m venv venv-test
source venv-test/bin/activate  # En Windows: venv-test\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt 2>&1 | tee /tmp/dash-pip-install.log

# Buscar conflictos
grep -i "conflict\|incompatible\|error" /tmp/dash-pip-install.log
```

**Resultado Esperado:**
```
(sin output - no se encontraron conflictos)
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (sin conflictos)
- [ ] ❌ Falla (especificar conflictos):

**Verificar versiones instaladas:**
```bash
pip list | grep -E "(pandas|requests|openpyxl|dash)"
```

Esperado:
- pandas >= 2.1.4
- requests >= 2.32.2
- openpyxl >= 3.1.5
- dash 2.14.1

Obtenido:
_____________________________________________

```bash
# Limpiar
deactivate
cd ..
rm -rf dash-app/venv-test
```

---

### PASO 5: Verificar Backend - Sin Conflictos Python ✓

**Objetivo:** Confirmar que las dependencias del backend se instalan correctamente

**Comandos:**
```bash
cd backend

# Crear virtualenv limpio
python -m venv venv-test
source venv-test/bin/activate  # En Windows: venv-test\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt 2>&1 | tee /tmp/backend-pip-install.log

# Buscar conflictos o duplicados
grep -i "conflict\|incompatible\|error" /tmp/backend-pip-install.log
```

**Resultado Esperado:**
```
(sin output - no se encontraron conflictos)
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (sin conflictos)
- [ ] ❌ Falla (especificar conflictos):

**Verificar versiones instaladas:**
```bash
pip list | grep -E "(Flask|pandas|numpy)"
```

Esperado:
- Flask >= 3.0.0, < 4.0.0
- pandas >= 2.1.4, < 3.0.0
- numpy >= 1.24.0, < 2.0.0

Obtenido:
_____________________________________________

```bash
# Limpiar
deactivate
cd ..
rm -rf backend/venv-test
```

---

### PASO 6: Test Completo - setup-from-scratch ✓

**Objetivo:** Ejecutar el setup completo del proyecto desde cero

**ADVERTENCIA:** Este paso tomará varios minutos y descargará imágenes Docker

**Comandos:**
```bash
cd /mnt/c/Users/jarriagada/OneDrive\ -\ sgscm.cl/Escritorio/Dash/mining-analytics-platform

# Ejecutar setup completo
time make setup-from-scratch 2>&1 | tee /tmp/setup-from-scratch.log
```

**Pasos que se ejecutarán:**
1. ✓ Limpiando proyecto...
2. ✓ Instalando dependencias locales...
3. ✓ Construyendo imágenes Docker...
4. ✓ Iniciando servicios Docker...
5. ✓ Inicializando y poblando base de datos...

**Resultado Esperado:**
```
============================================
✅ PROYECTO LISTO!
============================================

Los servicios están corriendo. Puedes acceder a:
  - Backend API:    http://localhost:5000
  - Frontend:       http://localhost:3000
  - Dash App:       http://localhost:8050

Para ver logs: make docker-logs
Para detener:  make docker-down
```

**Resultado Obtenido:**
- [ ] ✅ Pasa (setup completo sin errores)
- [ ] ❌ Falla en paso: ________ (especificar error):

**Tiempo de ejecución:**
real: ______m ______s
user: ______m ______s
sys:  ______m ______s

**Errores encontrados:**
_____________________________________________

---

### PASO 7: Verificar Servicios Corriendo ✓

**Objetivo:** Confirmar que todos los contenedores están activos

**Comandos:**
```bash
make status
```

**Resultado Esperado:**
Todos los contenedores deben mostrar estado "Up":
```
NAME                    STATUS
mining-analytics-db     Up X minutes
mining-analytics-backend Up X minutes
mining-analytics-frontend Up X minutes
mining-analytics-dash   Up X minutes
```

**Resultado Obtenido:**
- [ ] ✅ Todos los servicios "Up"
- [ ] ❌ Servicios con problemas (especificar):

| Servicio | Estado | Puertos | Notas |
|----------|--------|---------|-------|
| db       | Up/Down | 5476    |       |
| backend  | Up/Down | 5000    |       |
| frontend | Up/Down | 3000    |       |
| dash     | Up/Down | 8050    |       |

---

### PASO 8: Verificar Conectividad HTTP ✓

**Objetivo:** Confirmar que los servicios responden a peticiones HTTP

**Backend API:**
```bash
curl -I http://localhost:5000 2>&1 | head -1
```
Esperado: `HTTP/1.1 200 OK` o `HTTP/1.1 404 Not Found` (404 es aceptable si no hay ruta raíz)

Obtenido: _____________________________________________
- [ ] ✅ Responde (200 o 404)
- [ ] ❌ No responde o error

**Frontend:**
```bash
curl -I http://localhost:3000 2>&1 | head -1
```
Esperado: `HTTP/1.1 200 OK`

Obtenido: _____________________________________________
- [ ] ✅ Responde (200)
- [ ] ❌ No responde o error

**Dash App:**
```bash
curl -I http://localhost:8050 2>&1 | head -1
```
Esperado: `HTTP/1.1 200 OK`

Obtenido: _____________________________________________
- [ ] ✅ Responde (200)
- [ ] ❌ No responde o error

**Health Check Completo:**
```bash
echo "Backend:  $(curl -s -o /dev/null -w '%{http_code}' http://localhost:5000)"
echo "Frontend: $(curl -s -o /dev/null -w '%{http_code}' http://localhost:3000)"
echo "Dash App: $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8050)"
```

---

### PASO 9: Verificar Logs - Sin Errores Críticos ✓

**Objetivo:** Revisar logs para identificar errores o warnings importantes

**Comandos:**
```bash
# Ver últimas 50 líneas de logs de cada servicio
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail=50 backend | grep -i "error\|critical\|fatal"
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail=50 frontend | grep -i "error\|critical\|fatal"
docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail=50 dash | grep -i "error\|critical\|fatal"
```

**Resultado Esperado:**
```
(sin output significativo - algunos warnings menores son aceptables)
```

**Resultado Obtenido:**
- [ ] ✅ Sin errores críticos
- [ ] ⚠️  Warnings menores (especificar):
- [ ] ❌ Errores críticos encontrados:

**Errores/Warnings encontrados:**
_____________________________________________

---

### PASO 10: Test de Funcionalidad Básica ✓

**Objetivo:** Verificar que el sistema funciona a nivel básico

**Test 1 - Base de datos poblada:**
```bash
docker-compose -f docker-compose.yml -f docker-compose.dev.yml exec backend flask shell
```

Dentro del shell de Flask:
```python
from app import db
from app.models import Process  # Ajustar según tu modelo

# Verificar que hay datos
count = Process.query.count()
print(f"Registros en base de datos: {count}")
# Esperado: > 0

exit()
```

Resultado:
- [ ] ✅ Base de datos tiene datos
- [ ] ❌ Base de datos vacía o error

**Test 2 - Frontend accesible en navegador:**

Abrir en navegador: http://localhost:3000

- [ ] ✅ Página carga correctamente
- [ ] ❌ Error al cargar

**Test 3 - Dash App accesible en navegador:**

Abrir en navegador: http://localhost:8050

- [ ] ✅ Dashboard carga correctamente
- [ ] ❌ Error al cargar

**Test 4 - API responde con datos:**
```bash
# Ajustar endpoint según tu API
curl http://localhost:5000/api/processes | jq '.' | head -20
```

- [ ] ✅ API retorna datos JSON
- [ ] ❌ Error o sin respuesta

---

## 📊 Resumen de Resultados

### Checklist General

| # | Test | Estado | Notas |
|---|------|--------|-------|
| 1 | Makefile sin warnings | ⬜ | |
| 2 | clean-all sin errores | ⬜ | |
| 3 | Frontend paquetes actualizados | ⬜ | |
| 4 | Dash app sin conflictos | ⬜ | |
| 5 | Backend sin conflictos | ⬜ | |
| 6 | setup-from-scratch exitoso | ⬜ | |
| 7 | Servicios corriendo | ⬜ | |
| 8 | Conectividad HTTP | ⬜ | |
| 9 | Logs sin errores críticos | ⬜ | |
| 10 | Funcionalidad básica | ⬜ | |

**Resultado Final:**
- [ ] ✅ TODOS LOS TESTS PASARON
- [ ] ⚠️  ALGUNOS TESTS FALLARON (revisar notas)
- [ ] ❌ MÚLTIPLES TESTS FALLARON (requiere intervención)

---

## 🔧 Troubleshooting

### Si falla el Paso 6 (setup-from-scratch):

1. **Error en Paso 1 (clean-all):**
   ```bash
   # Manualmente detener y limpiar Docker
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml down -v
   docker system prune -f
   ```

2. **Error en Paso 2 (install-all):**
   ```bash
   # Verificar versiones de Node y Python
   node --version  # Debe ser v22.12+
   python --version  # Debe ser 3.10+
   ```

3. **Error en Paso 4 (docker-up):**
   ```bash
   # Ver logs específicos
   make docker-logs
   # Verificar puertos no estén ocupados
   netstat -ano | findstr "5000 3000 8050 5476"
   ```

4. **Error en Paso 5 (db-reset):**
   ```bash
   # Verificar que backend esté corriendo
   docker ps | grep backend
   # Ver logs del backend
   docker-compose -f docker-compose.yml -f docker-compose.dev.yml logs backend
   ```

### Si los servicios no responden (Paso 8):

```bash
# Reiniciar servicios
make docker-down
make docker-up

# Esperar 30 segundos
sleep 30

# Verificar de nuevo
make status
```

### Si hay errores de permisos (Windows WSL2):

```bash
# Asegurar que Docker Desktop esté configurado para WSL2
wsl --list --verbose

# Verificar integración WSL2 en Docker Desktop settings
```

---

## 📝 Notas Adicionales

**Fecha de verificación:** ________________

**Realizado por:** ________________

**Sistema operativo:** ________________

**Versiones:**
- Docker: ________________
- Docker Compose: ________________
- Node.js: ________________
- Python: ________________

**Tiempo total de verificación:** ________________

**Observaciones generales:**
________________________________________________________________
________________________________________________________________
________________________________________________________________
________________________________________________________________

---

## ✅ Firma de Aprobación

- [ ] Todas las correcciones fueron verificadas exitosamente
- [ ] El proyecto está listo para desarrollo
- [ ] La documentación está actualizada

**Aprobado por:** ________________
**Fecha:** ________________
**Firma:** ________________

---

**Documento generado por:** Claude Code
**Versión:** 1.0
**Última actualización:** 2025-12-03
