# Incubadoras · repositorio del equipo

Plantilla del curso **Contenedores DevOps** (CAM Learning). Cada equipo crea su repositorio con **Use this template**.

| Carpeta / archivo | Qué es |
|---|---|
| `app/`, `tests/`, `Dockerfile` | API (FastAPI) con CRUD de lecturas y `/version` |
| `web/` | Frontend: página, nginx sin root y plantilla de configuración (el Dockerfile lo escribe el equipo) |
| `compose.yaml` | API + PostgreSQL (el equipo agrega el frontend) |
| `.github/workflows/ci.yml` | Pruebas, prueba de humo con Compose y publicación en GHCR |
| `.devcontainer/` | Entorno de GitHub Codespaces |

Guía del laboratorio: la comparte el docente.
