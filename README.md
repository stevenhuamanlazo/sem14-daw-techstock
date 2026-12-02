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

