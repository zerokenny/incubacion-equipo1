import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def api(tmp_path, monkeypatch):
    monkeypatch.setenv("SQLITE_PATH", str(tmp_path / "prueba.db"))
    return TestClient(app)


def test_guardar_corregir_y_borrar(api):
    guardada = api.post("/incubadoras/7/lecturas", params={"temp": 38.4}).json()
    assert guardada["alerta"] is True

    ruta = f"/lecturas/{guardada['id']}"
    assert api.put(ruta, params={"temp": 37.5}).json()["alerta"] is False
    assert api.get("/lecturas").json() == [
        {"id": guardada["id"], "incubadora": 7, "temp": 37.5, "alerta": False}
    ]

    assert api.delete(ruta).status_code == 200
    assert api.get("/lecturas").json() == []
    assert api.delete(ruta).status_code == 404
    assert api.put(ruta, params={"temp": 37.5}).status_code == 404


def test_resumen_usa_la_ultima_lectura(api):
    for incubadora, temp in [(7, 38.4), (7, 37.6), (2, 36.0)]:
        api.post(f"/incubadoras/{incubadora}/lecturas", params={"temp": temp})
    assert api.get("/resumen").json() == [
        {"incubadora": 2, "lecturas": 1, "alertas": 1, "promedio": 36.0, "ultima": 36.0, "en_alerta": True},
        {"incubadora": 7, "lecturas": 2, "alertas": 1, "promedio": 38.0, "ultima": 37.6, "en_alerta": False},
    ]
