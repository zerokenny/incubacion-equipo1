from datetime import timedelta

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.reglas import hoy


@pytest.fixture
def api(tmp_path, monkeypatch):
    monkeypatch.setenv("SQLITE_PATH", str(tmp_path / "prueba.db"))
    return TestClient(app)


def prestar(api, dias, area="Soporte", equipo="Laptop 01"):
    """Registra un préstamo que se debe devolver dentro de `dias` (negativo: ya venció)."""
    devolver = (hoy() + timedelta(days=dias)).isoformat()
    datos = {"equipo": equipo, "persona": "Persona A", "area": area, "devolver": devolver}
    return api.post("/prestamos", json=datos)


def test_registrar_devolver_y_borrar(api):
    guardado = prestar(api, dias=-3).json()
    assert guardado["atrasado"] is True
    assert api.get("/prestamos").json()[0]["atrasado"] is True

    ruta = f"/prestamos/{guardado['id']}"
    assert api.put(f"{ruta}/devolver").status_code == 200
    fila = api.get("/prestamos").json()[0]
    assert (fila["devuelto"], fila["atrasado"]) == (True, False)

    assert api.delete(ruta).status_code == 200
    assert api.get("/prestamos").json() == []
    assert api.delete(ruta).status_code == 404
    assert api.put(f"{ruta}/devolver").status_code == 404


def test_no_acepta_equipo_vacio(api):
    assert prestar(api, dias=1, equipo="   ").status_code == 422


def test_resumen_por_area(api):
    prestar(api, dias=-1)
    prestar(api, dias=2)
    devuelto = prestar(api, dias=-5, area="Proyectos").json()["id"]
    api.put(f"/prestamos/{devuelto}/devolver")
    assert api.get("/resumen").json() == [
        {"area": "Proyectos", "a_tiempo": 0, "atrasados": 0, "devueltos": 1},
        {"area": "Soporte", "a_tiempo": 1, "atrasados": 1, "devueltos": 0},
    ]
