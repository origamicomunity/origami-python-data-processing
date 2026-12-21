"""Knowledge Vault · Unidad 02. Sustituye solo los cuatro raise de los bloques TODO."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .agenda import completar_por_id
from .archivos import guardar, leer
from .contrato import objeto_unico, validar


def serializar(tareas, talleres):
    """Valida las dos listas y devuelve un único texto JSON con tildes e indentación de dos espacios."""
    doc = validar({"tareas": tareas, "talleres": talleres})
    return json.dumps(doc, ensure_ascii=False, indent=2, allow_nan=False)


def recuperar(ruta):
    """Devuelve el documento validado o None si no existe. Un archivo dañado debe dar error."""
    texto = leer(ruta)
    if texto is None:
        return None
    if not texto.strip():
        raise ValueError("El archivo está vacío.")
    doc = json.loads(texto, object_pairs_hook=objeto_unico)
    return validar(doc)


def reemplazar(ruta, texto):
    """Ya está resuelto. Escribe al lado del destino y publica solo tras cerrar la copia."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=ruta.parent) as carpeta:
        provisional = Path(carpeta) / "nuevo.json"
        guardar(provisional, texto)
        provisional.replace(ruta)


def guardar_agenda(ruta, tareas, talleres):
    """Comprueba el destino, prepara el documento completo y reemplaza con la ayuda anterior."""
    recuperar(ruta)
    texto = serializar(tareas, talleres)
    reemplazar(ruta, texto)


def completar_guardada(ruta, identificador):
    """Devuelve 'sin agenda', 'ausente', 'ya hecha' o 'completada'. Guarda solo si cambió."""
    doc = recuperar(ruta)
    if doc is None:
        return "sin agenda"
    actual, estado = completar_por_id(doc["tareas"], identificador)
    if estado == "completada":
        guardar_agenda(ruta, actual, doc["talleres"])
    return estado
