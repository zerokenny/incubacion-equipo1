from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, StringConstraints

from app.base import conectar
from app.reglas import esta_atrasado, hoy

router = APIRouter()

Texto = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=60)]


class Prestamo(BaseModel):
    equipo: Texto
    persona: Texto
    area: Texto
    devolver: date


@router.post("/prestamos")
def registrar(p: Prestamo):
    with conectar() as conn:
        cur = conn.execute(
            "INSERT INTO prestamos (equipo, persona, area, devolver) VALUES (?, ?, ?, ?)",
            (p.equipo, p.persona, p.area, p.devolver.isoformat()),
        )
    return {"id": cur.lastrowid, "atrasado": esta_atrasado(p.devolver, False, hoy())}


@router.get("/prestamos")
def listar():
    with conectar() as conn:
        filas = conn.execute(
            "SELECT id, equipo, persona, area, devolver, devuelto FROM prestamos ORDER BY id DESC LIMIT 50"
        ).fetchall()
    dia = hoy()
    return [
        {
            "id": i,
            "equipo": equipo,
            "persona": persona,
            "area": area,
            "devolver": devolver,
            "devuelto": bool(devuelto),
            "atrasado": esta_atrasado(date.fromisoformat(devolver), bool(devuelto), dia),
        }
        for i, equipo, persona, area, devolver, devuelto in filas
    ]


@router.put("/prestamos/{prestamo_id}/devolver")
def marcar_devuelto(prestamo_id: int):
    with conectar() as conn:
        cur = conn.execute("UPDATE prestamos SET devuelto = 1 WHERE id = ?", (prestamo_id,))
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe ese préstamo")
    return {"id": prestamo_id, "devuelto": True}


@router.delete("/prestamos/{prestamo_id}")
def borrar(prestamo_id: int):
    with conectar() as conn:
        cur = conn.execute("DELETE FROM prestamos WHERE id = ?", (prestamo_id,))
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe ese préstamo")
    return {"id": prestamo_id, "borrado": True}
