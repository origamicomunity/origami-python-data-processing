"""Unidad 01 · Una copia legible de la agenda. Edita los cuatro bloques."""
from pathlib import Path

from .tareas import ficha


def ruta_informe():
    """Devuelve un Path absoluto a datos/agenda.txt desde la raíz del proyecto."""
    return Path(__file__).resolve().parent.parent / "datos" / "agenda.txt"


def guardar(ruta, texto):
    """Crea las carpetas necesarias y reemplaza solo el informe indicado."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", encoding="utf-8") as archivo:
        archivo.write(texto)


def leer(ruta):
    """Devuelve todo el texto o None si falta el archivo. Conserva los espacios."""
    try:
        with ruta.open("r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return None


def exportar(tareas, ruta):
    """Guarda una ficha por línea en el orden recibido, sin salto al final."""
    lineas = [ficha(tarea) for tarea in tareas]
    guardar(ruta, "\n".join(lineas))
