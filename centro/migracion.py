"""Knowledge Vault · Unidad 05. Sustituye los cuatro raise y conserva los marcadores."""
import sqlite3

from .boveda import recuperar
from .sqlite_agenda import insertar_tarea


def leer_lote(ruta):
    """Recupera el documento validado. Si falta, lanza ValueError con el motivo."""
    documento = recuperar(ruta)
    if documento is None:
        raise ValueError("Falta el JSON de origen")
    return documento


def agregar_taller(db, taller):
    """Ejemplo resuelto. El esquema de la 04 guarda el código y el nombre."""
    codigo, nombre = taller["id"], taller["nombre"]
    anterior = db.execute("SELECT nombre FROM talleres WHERE id = ?", (codigo,)).fetchone()
    if anterior is None:
        db.execute("INSERT INTO talleres (id, nombre) VALUES (?, ?)", (codigo, nombre))
        return True
    if anterior != (nombre,):
        raise ValueError(f"Conflicto en taller {codigo}")
    return False


def agregar_tarea(db, tarea):
    """Devuelve True al insertar, False si coincide y lanza ValueError si el ID tiene otros datos."""
    n = tarea["id"]
    anterior = db.execute("""
        SELECT title, priority, completed, taller_id
        FROM tareas WHERE id = ?
    """, (n,)).fetchone()
    if anterior is None:
        insertar_tarea(db, tarea)
        return True
    valores = (tarea["title"], tarea["priority"],
               tarea["completed"], tarea["taller_id"])
    if anterior != valores:
        raise ValueError(f"Conflicto en tarea {n}")
    return False


def aplicar_lote(db, documento):
    """Procesa un documento validado en una sola transacción. Devuelve (talleres nuevos, tareas nuevas)."""
    if db.in_transaction:
        raise ValueError("La conexión ya tiene una transacción abierta.")
    talleres = 0
    tareas = 0
    with db:
        db.execute("BEGIN IMMEDIATE")
        for taller in documento["talleres"]:
            if agregar_taller(db, taller):
                talleres += 1
        for tarea in documento["tareas"]:
            if agregar_tarea(db, tarea):
                tareas += 1
    return talleres, tareas


def registrar_error(registro, error):
    """El registro es externo a SQLite. Cada intento fallido añade una sola línea."""
    registro.parent.mkdir(parents=True, exist_ok=True)
    detalle = " ".join(str(error).splitlines())
    with registro.open("a", encoding="utf-8") as archivo:
        archivo.write(f"{type(error).__name__} · {detalle}\n")


def migrar(db, ruta, registro):
    """Lee, aplica y devuelve los contadores. Registra los fallos previstos y vuelve a lanzarlos."""
    try:
        documento = leer_lote(ruta)
        return aplicar_lote(db, documento)
    except (ValueError, OSError, sqlite3.Error, OverflowError) as error:
        registrar_error(registro, error)
        raise
