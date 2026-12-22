from collections import defaultdict
from datetime import date

from fastapi import APIRouter

from app.base import conectar
from app.reglas import esta_atrasado, hoy

router = APIRouter()


@router.get("/resumen")
def resumen():
    """Una fila por área: a tiempo, atrasados y devueltos."""
    with conectar() as conn:
        filas = conn.execute("SELECT area, devolver, devuelto FROM prestamos").fetchall()
    areas = defaultdict(lambda: {"a_tiempo": 0, "atrasados": 0, "devueltos": 0})
    dia = hoy()
    for area, devolver, devuelto in filas:
        if devuelto:
            areas[area]["devueltos"] += 1
        elif esta_atrasado(date.fromisoformat(devolver), False, dia):
            areas[area]["atrasados"] += 1
        else:
            areas[area]["a_tiempo"] += 1
    return [{"area": area, **areas[area]} for area in sorted(areas)]
