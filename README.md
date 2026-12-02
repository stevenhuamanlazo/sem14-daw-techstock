# TechStock - Microservicio de inventario

Django 5, Django REST Framework, PostgreSQL 15, Gunicorn y Docker Compose.

**Autor:** Steven Huamanlazo Pariona

## Instalación y despliegue

1. `git clone https://github.com/stevenhuamanlazo/sem14-daw-techstock.git`
2. `cd sem14-daw-techstock`
3. `copy .env.example .env` y cambiar la clave y la contraseña
4. `docker compose up --build -d`
5. `docker compose exec web python manage.py migrate`
6. `docker compose exec web python manage.py seed_data`
7. Abrir http://localhost:8000/

## Arquitectura

```mermaid
flowchart LR
  U[Navegador / Postman] -->|8000-8001| W[web: Django + Gunicorn]
  W -->|red interna backend, 5432| D[(db: PostgreSQL 15)]
  D --- V[(volumen postgres_data)]
```

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | / | Panel de inventario |
| GET | /health/ | Estado del servicio y la base de datos |
| GET, POST | /api/categories/ | Categorías |
| GET, POST | /api/products/ | Productos (`?search=`, `?ordering=`) |
| GET, PUT, PATCH, DELETE | /api/products/{id}/ | Detalle de producto |
| GET | /api/products/low-stock/ | Stock bajo |
| GET | /api/products/summary/ | Resumen valorizado |
| GET, POST | /api/movements/ | Entradas y salidas |

## Decisiones técnicas

- Multi-stage build sobre `python:3.11-slim` y usuario no-root `app`.
- `requirements.txt` se copia primero para aprovechar la caché de capas.
- PostgreSQL sin puertos publicados, en una red interna.
- Credenciales en `.env`, fuera del repositorio.
- `/health/` devuelve 200 solo si la base de datos responde; si no, 503.
- Gunicorn como servidor y WhiteNoise para archivos estáticos.
- Rango de puertos 8000-8001 para poder escalar a dos réplicas.

## Comandos de operación

- `docker compose ps`
- `docker compose logs web`
- `docker compose up -d --scale web=2`
- `docker stats --no-stream`
- `docker compose down`

## Problemas encontrados

- Django generó comillas simples y los reemplazos no registraban la app `api`; se corrigió `INSTALLED_APPS`.
- Docker no estaba instalado y faltaba WSL; se instalaron ambos y se reinició el equipo.

## Uso de IA

Se usó Claude como asistente para generar código y comandos PowerShell (incluidos Dockerfile, Compose y health check) y para depurar errores, con autorización del docente.


## Validación y calidad

| Prueba | Resultado esperado |
|---|---|
| `/health/` con la base de datos activa | 200 |
| `/health/` con `docker compose stop db` | 503 |
| `docker compose exec web whoami` | app |
| `docker compose up -d --scale web=2` | Réplicas en los puertos 8000 y 8001 |
| `python manage.py test api` | Pruebas de API, stock y health |

Cada push ejecuta las pruebas y construye la imagen con GitHub Actions.

## Documentación interactiva

Swagger disponible en http://localhost:8000/api/docs/ (esquema en `/api/schema/`).
El panel principal muestra stock por categoría e historial de movimientos.
