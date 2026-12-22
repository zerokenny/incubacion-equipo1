from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.reglas import esta_atrasado

HOY = date(2026, 12, 22)


@pytest.mark.parametrize(
    "devolver, atrasado",
    [(date(2026, 12, 21), True), (date(2026, 12, 22), False), (date(2026, 12, 23), False)],
)
def test_limite_de_la_fecha(devolver, atrasado):
    assert esta_atrasado(devolver, devuelto=False, dia=HOY) is atrasado


def test_devuelto_nunca_esta_atrasado():
    assert esta_atrasado(date(2026, 1, 1), devuelto=True, dia=HOY) is False


def test_version_por_defecto():
    r = TestClient(app).get("/version")
    assert r.status_code == 200
    assert r.json()["servicio"] == "api"
