# Mining Analytics Platform

Plataforma de analítica para minería con React, Flask y Dash.

## Arquitectura

Ver `architecture_plan.md` para detalles completos.

## Requisitos Previos

- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- Make (opcional, para usar el Makefile)

## Instalación Rápida

1. Clonar el repositorio
2. Copiar `.env.example` a `.env`
3. Ejecutar `make install-all` (o instalar dependencias manualmente)
4. Ejecutar `make dev` para levantar el entorno de desarrollo con Docker

## Comandos

Ver `Makefile` para la lista completa de comandos.

## Estructura

- `/backend`: API Flask
- `/frontend`: App React
- `/dash-app`: App Dash Plotly
- `/docker`: Configuración de contenedores
