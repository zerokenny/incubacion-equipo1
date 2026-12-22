import os
import sqlite3
from contextlib import contextmanager


@contextmanager
def conectar():
    """Abre la base SQLite (la crea si no existe), confirma al salir y la cierra.

    En AWS Lambda solo se puede escribir en /tmp y su contenido es temporal.
    """
    conn = sqlite3.connect(os.environ.get("SQLITE_PATH", "/tmp/incubadora.db"))
    try:
        with conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS lecturas "
                "(id INTEGER PRIMARY KEY AUTOINCREMENT, incubadora INTEGER, temp REAL, alerta INTEGER)"
            )
            yield conn
    finally:
        conn.close()
