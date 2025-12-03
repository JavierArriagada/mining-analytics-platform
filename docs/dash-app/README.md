# Dash App - Mining Analytics Platform

Aplicación Dash para visualización de KPIs de analítica minera.

## 🚀 Stack Tecnológico

- **Framework**: Dash 2.14+
- **Componentes**: Dash Bootstrap Components
- **Tema**: DARKLY (Bootstrap)
- **Gráficos**: Plotly

## 📁 Estructura del Proyecto

```
dash-app/
├── app/
│   ├── __init__.py
│   ├── main.py              # Application factory
│   ├── config.py            # Configuración
│   ├── layouts/             # Layouts de páginas
│   │   ├── base.py          # Layout base
│   │   └── kpi_dashboard.py # Dashboard de KPIs
│   ├── callbacks/           # Callbacks de Dash
│   │   └── kpi_callbacks.py
│   ├── components/          # Componentes reutilizables
│   │   ├── kpi_card.py
│   │   └── date_picker.py
│   ├── data/                # Capa de datos
│   │   ├── api_client.py    # Cliente API backend
│   │   └── processors.py    # Procesamiento de datos
│   └── assets/              # CSS, imágenes
├── requirements.txt
└── Makefile
```

## ⚙️ Configuración

### Variables de Entorno

Crear `.env` en la raíz del proyecto:

```bash
# Backend API URL
BACKEND_API_URL=http://localhost:5000

# Dash App Settings
DASH_DEBUG=true
DASH_PORT=8050
```

### Instalación

```bash
# Instalar dependencias
cd dash-app
pip install -r requirements.txt

# O usar Make
make install
```

## 🏃 Ejecución

### Modo Desarrollo

```bash
# Usando Make
make run

# O directamente
python -m app
```

La aplicación estará disponible en `http://localhost:8050`

### Hot Reload

El hot reload está habilitado automáticamente en modo desarrollo:
- Cambios en Python → Recarga automática
- Ver [HOT_RELOAD.md](../guides/HOT_RELOAD.md) para más detalles

## 📊 Componentes Principales

### KPI Dashboard

Dashboard principal que muestra:
- **Recovery Rate**: Porcentaje de recuperación del proceso
- **Availability**: Disponibilidad de equipos
- **Energy Consumption**: Consumo energético
- **TPH**: Toneladas por hora

### API Client

Cliente HTTP para comunicarse con el backend Flask:

```python
from app.data.api_client import APIClient

client = APIClient()
kpis = client.get_kpis_dashboard(period='24h')
```

### KPI Card Component

Tarjeta reutilizable para mostrar KPIs:

```python
from app.components.kpi_card import create_kpi_card

card = create_kpi_card(
    title="Recovery Rate",
    value=85.2,
    unit="%",
    trend="up",
    color="success"
)
```

## 🔄 Callbacks

Los callbacks manejan la interactividad de la aplicación:

```python
@app.callback(
    Output('kpi-cards', 'children'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date')
)
def update_kpis(start_date, end_date):
    # Lógica de actualización
    return updated_cards
```

## 🎨 Estilos

### Bootstrap Theme

Usa el tema DARKLY de Bootstrap:
- Colores oscuros profesionales
- Diseño moderno para entornos industriales

### Custom CSS

Estilos personalizados en `app/assets/style.css`:
- Variables de colores mineros
- Animaciones de KPI cards
- Responsive design

## 🛠️ Comandos Make

```bash
make install    # Instalar dependencias
make run        # Ejecutar en modo desarrollo
make clean      # Limpiar archivos temporales
```

## 📦 Dependencias Principales

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| dash | 2.14+ | Framework principal |
| dash-bootstrap-components | 1.5+ | Componentes UI |
| plotly | 5.17+ | Gráficos interactivos |
| requests | 2.31+ | Cliente HTTP |
| python-dotenv | 1.0+ | Variables de entorno |

## 🔌 Integración con Backend

La aplicación Dash consume la API REST del backend Flask:

```
Dash App (Puerto 8050) → Backend API (Puerto 5000)
```

**Endpoints utilizados:**
- `GET /api/kpis/dashboard?period=24h` - Dashboard de KPIs
- `GET /api/process-data/latest?limit=100` - Datos recientes
- `GET /api/kpis/trends/{kpi_type}?days=30` - Tendencias

Ver [API_REFERENCE.md](../backend/API_REFERENCE.md) para documentación completa.

## 🐛 Troubleshooting

### Error: Connection Refused al Backend

```bash
# Verificar que el backend esté corriendo
cd backend
make run

# Verificar URL en .env
echo $BACKEND_API_URL
```

### Puerto 8050 en Uso

```bash
# Cambiar puerto en .env
DASH_PORT=8051
```

### Hot Reload No Funciona

Ver guía detallada: [HOT_RELOAD.md](../guides/HOT_RELOAD.md)

## 📚 Recursos

- [Dash Documentation](https://dash.plotly.com/)
- [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/)
- [Plotly Python](https://plotly.com/python/)

## 🔄 Roadmap

- [x] Dashboard básico de KPIs
- [x] Integración con API backend
- [x] Componentes reutilizables
- [ ] Filtros avanzados de fecha/hora
- [ ] Exportación de gráficos
- [ ] Modo offline con cache
- [ ] Autenticación (Fase 6)

---

**Mantenido por**: Mining Analytics Team
**Última actualización**: 2025-12-03
