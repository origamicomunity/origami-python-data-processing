"""Unidad 04 · Sustituye los cuatro raise. La terminal gestiona el cierre y la confirmación."""
import sqlite3


def abrir(ruta):
    """Abre la ruta indicada, activa las claves foráneas y devuelve la conexión abierta."""
    db = sqlite3.connect(ruta)
    db.execute("PRAGMA foreign_keys = ON")
    return db


def crear_tablas(db):
    """Crea talleres y tareas si faltan. Conserva las filas si se repite la llamada."""
    db.execute("""
        CREATE TABLE IF NOT EXISTS talleres (
            id TEXT PRIMARY KEY NOT NULL,
            nombre TEXT NOT NULL
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY CHECK (id >= 0),
            title TEXT NOT NULL,
            priority TEXT NOT NULL CHECK (priority IN ('alta', 'media', 'baja')),
            completed INTEGER NOT NULL CHECK (completed IN (0, 1)),
            taller_id TEXT REFERENCES talleres(id)
        )
    """)


def insertar_tarea(db, tarea):
    """Inserta id, title, priority, completed y taller_id con parámetros. Deja pasar los errores."""
    db.execute("""
        INSERT INTO tareas (id, title, priority, completed, taller_id)
        VALUES (?, ?, ?, ?, ?)
    """, (tarea["id"], tarea["title"], tarea["priority"],
          tarea["completed"], tarea["taller_id"]))


def informe(db, hecha):
    """Devuelve tuplas (id, title, nombre) por ID ascendente. Usa 'Sin taller' si falta el vínculo."""
    return db.execute("""
        SELECT t.id, t.title, COALESCE(w.nombre, 'Sin taller')
        FROM tareas AS t
        LEFT JOIN talleres AS w ON w.id = t.taller_id
        WHERE t.completed = ?
        ORDER BY t.id
    """, (hecha,)).fetchall()
