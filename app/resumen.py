from fastapi import APIRouter

from app.base import conectar

router = APIRouter()


@router.get("/resumen")
def resumen():
    """Una fila por incubadora: total, alertas, promedio y estado de su última lectura."""
    with conectar() as conn:
        filas = conn.execute(
            "SELECT r.incubadora, r.total, r.alertas, r.promedio, u.temp, u.alerta "
            "FROM (SELECT incubadora, count(*) AS total, sum(alerta) AS alertas, "
            "      round(avg(temp), 1) AS promedio, max(id) AS ultimo_id "
            "      FROM lecturas GROUP BY incubadora) r "
            "JOIN lecturas u ON u.id = r.ultimo_id ORDER BY r.incubadora"
        ).fetchall()
    return [
        {
            "incubadora": inc,
            "lecturas": total,
            "alertas": alertas,
            "promedio": prom,
            "ultima": ultima,
            "en_alerta": bool(en_alerta),
        }
        for inc, total, alertas, prom, ultima, en_alerta in filas
    ]
