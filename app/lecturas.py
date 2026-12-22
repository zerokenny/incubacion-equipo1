from fastapi import APIRouter, HTTPException

from app.alertas import fuera_de_rango
from app.base import conectar

router = APIRouter()


@router.post("/incubadoras/{incubadora_id}/lecturas")
def guardar(incubadora_id: int, temp: float):
    alerta = fuera_de_rango(temp)
    with conectar() as conn:
        cur = conn.execute(
            "INSERT INTO lecturas (incubadora, temp, alerta) VALUES (?, ?, ?)",
            (incubadora_id, round(temp, 1), alerta),
        )
    return {"id": cur.lastrowid, "guardada": True, "alerta": alerta}


@router.get("/lecturas")
def listar():
    with conectar() as conn:
        filas = conn.execute(
            "SELECT id, incubadora, temp, alerta FROM lecturas ORDER BY id DESC LIMIT 50"
        ).fetchall()
    return [{"id": i, "incubadora": inc, "temp": t, "alerta": bool(a)} for i, inc, t, a in filas]


@router.put("/lecturas/{lectura_id}")
def corregir(lectura_id: int, temp: float):
    alerta = fuera_de_rango(temp)
    with conectar() as conn:
        cur = conn.execute(
            "UPDATE lecturas SET temp = ?, alerta = ? WHERE id = ?", (round(temp, 1), alerta, lectura_id)
        )
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe esa lectura")
    return {"id": lectura_id, "temp": temp, "alerta": alerta}


@router.delete("/lecturas/{lectura_id}")
def borrar(lectura_id: int):
    with conectar() as conn:
        cur = conn.execute("DELETE FROM lecturas WHERE id = ?", (lectura_id,))
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe esa lectura")
    return {"id": lectura_id, "borrada": True}
