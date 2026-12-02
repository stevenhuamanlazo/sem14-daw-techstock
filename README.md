<div align="center">

# 📦 TechStock

**Control de inventario para una tienda de tecnología**

![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.16-A30000)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)

</div>

![Panel de inventario](docs/img/panel.png)

## Características

- Catálogo de productos con SKU y categorías, búsqueda y ordenamiento.
- Entradas y salidas que actualizan el stock y rechazan salidas sin existencias.
- Alertas de stock bajo y valorización del inventario en soles.
- Panel web con filtros, historial e indicador del estado del servicio.
- API REST documentada con Swagger.
- Imagen multi-stage con usuario no-root y verificación de salud.

## Novedades

- Nginx balancea dos réplicas de la aplicación en http://localhost:8000/.
- Consultar es público; registrar o modificar requiere iniciar sesión.
- Exportación del inventario en `/api/products/export/`.
- Límites de recursos y rotación de logs por contenedor.

Crear el primer usuario: `docker compose exec web python manage.py createsuperuser`

## Arquitectura

```mermaid
flowchart LR
  U[Navegador / Postman] -->|8000| N[nginx]
  N -->|red frontend| W1[web 1]
  N -->|red frontend| W2[web 2]
  W1 -->|red interna backend| D[(PostgreSQL 15)]
  W2 -->|red interna backend| D
  D --- V[(volumen postgres_data)]
```

## Inicio rápido

1. `git clone https://github.com/stevenhuamanlazo/sem14-daw-techstock.git`
2. `cd sem14-daw-techstock`
3. `copy .env.example .env` y cambiar la clave y la contraseña
4. `docker compose up --build -d`
5. `docker compose exec web python manage.py migrate`
6. `docker compose exec web python manage.py seed_data`
7. Abrir http://localhost:8000/

La documentación Swagger queda en http://localhost:8000/api/docs/. Se levantan dos réplicas detrás de Nginx.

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
| GET | /api/docs/ | Documentación Swagger |

### Ejemplo: registrar una salida

```http
POST /api/movements/
Content-Type: application/json

{"product": 1, "movement_type": "OUT", "quantity": 2, "note": "Venta en tienda"}
```

## Evidencias

| Documentación Swagger | Prueba con Postman |
|---|---|
| ![Swagger](docs/img/swagger.png) | ![Postman](docs/img/postman.png) |

**Dos réplicas y consumo de recursos**

![docker stats](docs/img/docker-stats.png)

**Health check con la base de datos detenida (503)**

![Health 503](docs/img/health-503.png)

## Validación y calidad

| Prueba | Resultado esperado |
|---|---|
| `/health/` con la base de datos activa | 200 |
| `/health/` con `docker compose stop db` | 503 |
| `docker compose exec web whoami` | app |
| `docker compose ps` | nginx, db y dos réplicas de web |
| `python manage.py test api` | Pruebas de API, stock y health |

Cada push ejecuta las pruebas y construye la imagen con GitHub Actions.

## Decisiones técnicas

- Multi-stage build sobre `python:3.11-slim` y usuario no-root `app`.
- `requirements.txt` se copia primero para aprovechar la caché de capas.
- PostgreSQL sin puertos publicados, en una red interna.
- Credenciales en `.env`, fuera del repositorio.
- `/health/` devuelve 200 solo si la base de datos responde; si no, 503.
- Gunicorn como servidor y WhiteNoise para archivos estáticos.
- Nginx publica un solo puerto y reparte las peticiones entre las réplicas.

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

## Autor

**Steven Huamanlazo Pariona** · Desarrollo de Aplicaciones Web (IS093A) · UNCP
