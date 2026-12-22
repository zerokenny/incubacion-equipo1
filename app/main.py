import os

from fastapi import FastAPI

from app.prestamos import router as prestamos_router
from app.resumen import router as resumen_router

app = FastAPI(title="API Equipos prestados")


@app.get("/version")
def version():
    """Versión de la imagen: se fija al construir (docker build --build-arg VERSION=...)."""
    return {"servicio": "api", "version": os.environ.get("APP_VERSION", "dev")}


app.include_router(prestamos_router)
app.include_router(resumen_router)
