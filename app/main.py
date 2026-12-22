import os

from fastapi import FastAPI

from app.alertas import fuera_de_rango
from app.lecturas import router as lecturas_router
from app.resumen import router as resumen_router

app = FastAPI(title="API Incubación")


@app.get("/incubadoras/{incubadora_id}/estado")
def estado(incubadora_id: int, temp: float):
    return {"incubadora": incubadora_id, "temp": temp, "alerta": fuera_de_rango(temp)}


@app.get("/version")
def version():
    """Versión de la imagen: se fija al construir (docker build --build-arg VERSION=...)."""
    return {"servicio": "api", "version": os.environ.get("APP_VERSION", "dev")}


app.include_router(lecturas_router)
app.include_router(resumen_router)
