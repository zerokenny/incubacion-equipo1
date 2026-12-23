# Equipos prestados · Equipo 1

App pequeña para saber qué equipos están prestados, quién los tiene y cuáles ya debieron devolverse.
Proyecto del curso **Contenedores DevOps**. Todos los datos son inventados.

El repositorio se llama `incubacion-equipo1` porque AWS reconoce al equipo por ese nombre.

## Ficha del proyecto

| | |
|---|---|
| **Problema que resuelve** | Equipos prestados que no se devuelven a tiempo porque nadie lleva el control |
| **Quién lo usaría** | Personal de soporte que presta laptops, proyectores y otros equipos |
| **Función 1** | Registrar un préstamo e indicar si está atrasado |
| **Función 2** | Listar los préstamos, marcarlos como devueltos y borrarlos |
| **Función 3** | Resumen por área: a tiempo, atrasados y devueltos |
| **Datos que guarda** | Equipo, persona, área, fecha de devolución y si se devolvió (inventados) |
| **Tecnología** | Python, FastAPI, SQLite, nginx, Docker, GitHub Actions y AWS |
| **¿Es interno?** | No: proyecto del curso, hecho a partir de la plantilla del docente |

**La regla:** un equipo está atrasado si no se devolvió y ya pasó su fecha. El mismo día todavía está a tiempo.

## Del código a la nube

```
push a main → pruebas → compose → publicar (GHCR) → desplegar (ECR → AWS Lambda)
```

GitHub Actions construye y prueba los contenedores, y entra a AWS con un pase temporal (OIDC), sin claves guardadas.
Un Pull Request solo corre `pruebas` y `compose`: nunca publica ni despliega.

`desplegar` necesita la variable de repositorio `AWS_ROLE_ARN` (Settings › Secrets and variables › Actions › Variables).

### Pruebas, producción y rollback

El merge a `main` actualiza **pruebas** (la URL de la función). **Producción** es el alias `produccion` y cambia solo cuando alguien lo aprueba:

1. **Actions › Promover a producción › Run workflow.** El resumen muestra qué hay en cada ambiente y la versión buena actual: anótala.
2. **Review deployments › Approve and deploy.**
3. Para volver atrás: **Actions › Rollback de producción**, con el número anotado.

Solo el frontend tiene versiones: los dos ambientes comparten la misma API y sus datos.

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
