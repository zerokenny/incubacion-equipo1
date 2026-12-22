from fastapi import APIRouter

from app.lecturas import conectar

router = APIRouter()


@router.get("/resumen")
def resumen():
    """Una fila por incubadora: total, alertas, promedio y estado de su última lectura."""
    with conectar() as conn:
        filas = conn.execute(
            "SELECT incubadora, count(*), count(*) FILTER (WHERE alerta), round(avg(temp), 1), "
            "(array_agg(temp ORDER BY id DESC))[1], (array_agg(alerta ORDER BY id DESC))[1] "
            "FROM lecturas GROUP BY incubadora ORDER BY incubadora"
        ).fetchall()
    return [
        {
            "incubadora": inc,
            "lecturas": total,
            "alertas": alertas,
            "promedio": float(prom),
            "ultima": float(ultima),
            "en_alerta": en_alerta,
        }
        for inc, total, alertas, prom, ultima, en_alerta in filas
    ]
