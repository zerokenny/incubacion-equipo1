from datetime import date, datetime, timedelta, timezone

# Hora de Perú. AWS trabaja en UTC: sin esto, el día cambiaría a las 7 p. m.
PERU = timezone(timedelta(hours=-5))


def hoy() -> date:
    return datetime.now(PERU).date()


def esta_atrasado(devolver: date, devuelto: bool, dia: date) -> bool:
    """True si el equipo no se devolvió y ya pasó su fecha. El mismo día aún está a tiempo."""
    return not devuelto and dia > devolver
