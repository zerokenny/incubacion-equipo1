# Incubadoras · Equipo 1

App pequeña para saber a tiempo si una incubadora está fuera del rango de temperatura (37,2 a 37,9 °C).
Proyecto del curso **Contenedores DevOps**. Todos los datos son inventados.

## Ficha del proyecto

| | |
|---|---|
| **Problema que resuelve** | Detectar a tiempo una incubadora fuera de rango |
| **Quién lo usaría** | Personal que vigila las incubadoras |
| **Función 1** | Guardar una lectura e indicar si genera alerta |
| **Función 2** | Listar, corregir y borrar lecturas |
| **Función 3 (propia)** | Resumen por incubadora: lecturas, alertas, promedio y estado actual |
| **Datos que guarda** | Número de incubadora, temperatura y alerta |
| **Tecnología** | Python, FastAPI, SQLite, nginx, Docker, GitHub Actions y AWS |
| **¿Es interno?** | No: parte de la aplicación de ejemplo del curso |

## Del código a la nube

```
push a main → pruebas → compose → publicar (GHCR) → desplegar (ECR → AWS Lambda)
```

GitHub Actions construye y prueba los contenedores, y entra a AWS con un pase temporal (OIDC), sin claves guardadas.
Un Pull Request solo corre `pruebas` y `compose`: nunca publica ni despliega.

`desplegar` necesita la variable de repositorio `AWS_ROLE_ARN` (Settings › Secrets and variables › Actions › Variables).

## Los contenedores

```
navegador → web (nginx :8080) → api (FastAPI :8000) → SQLite (un archivo)
```

Con Compose, el archivo vive en un volumen y los datos se conservan. En AWS Lambda vive en `/tmp`, que es temporal:
los datos se pierden cuando AWS recicla la función o se despliega otra versión.

| Archivo | Qué es |
|---|---|
| `Dockerfile` | Imagen de la API |
| `web/Dockerfile` | Imagen del frontend (nginx sin root) |
| `compose.yaml` | Levanta los dos contenedores |
| `.github/workflows/ci.yml` | El pipeline completo |

## Verlo en un Codespace

**Code › Codespaces › Create codespace**, y en su terminal:

```bash
docker compose up -d --build --wait
```

Se abre en la pestaña **Ports › 8080**.
