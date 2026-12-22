import os

import psycopg
from fastapi import APIRouter, HTTPException

from app.alertas import fuera_de_rango

router = APIRouter()


def conectar():
    conn = psycopg.connect(os.environ["DATABASE_URL"], autocommit=True, connect_timeout=5)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS lecturas "
        "(id serial PRIMARY KEY, incubadora int, temp numeric(4,1), alerta boolean)"
    )
    return conn


@router.post("/incubadoras/{incubadora_id}/lecturas")
def guardar(incubadora_id: int, temp: float):
    alerta = fuera_de_rango(temp)
    with conectar() as conn:
        fila = conn.execute(
            "INSERT INTO lecturas (incubadora, temp, alerta) VALUES (%s, %s, %s) RETURNING id",
            (incubadora_id, temp, alerta),
        ).fetchone()
    return {"id": fila[0], "guardada": True, "alerta": alerta}


@router.get("/lecturas")
def listar():
    with conectar() as conn:
        filas = conn.execute(
            "SELECT id, incubadora, temp, alerta FROM lecturas ORDER BY id DESC LIMIT 50"
        ).fetchall()
    return [{"id": i, "incubadora": inc, "temp": float(t), "alerta": a} for i, inc, t, a in filas]


@router.put("/lecturas/{lectura_id}")
def corregir(lectura_id: int, temp: float):
    alerta = fuera_de_rango(temp)
    with conectar() as conn:
        cur = conn.execute(
            "UPDATE lecturas SET temp = %s, alerta = %s WHERE id = %s", (temp, alerta, lectura_id)
        )
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe esa lectura")
    return {"id": lectura_id, "temp": temp, "alerta": alerta}


@router.delete("/lecturas/{lectura_id}")
def borrar(lectura_id: int):
    with conectar() as conn:
        cur = conn.execute("DELETE FROM lecturas WHERE id = %s", (lectura_id,))
    if cur.rowcount == 0:
        raise HTTPException(404, "No existe esa lectura")
    return {"id": lectura_id, "borrada": True}
