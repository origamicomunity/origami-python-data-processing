"""Data Explorer · Unidad 06. Trabaja en los cuatro bloques de la entrega."""
import json

from .archivos import leer
from .boveda import guardar_agenda, recuperar, reemplazar
from .consultas import consultar_catalogo
from .contrato import exigir, objeto_unico

CAMPOS = ("id", "nombre", "modalidad", "nivel", "precio_mxn", "cupos")
SALIDAS = ("catalogo", "documentos", "auditoria")


def codificar(valor):
    """Prepara texto JSON legible. El orden de las claves no afecta la comparación."""
    return json.dumps(valor, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)


def abrir_json(ruta):
    """Recupera una salida de datos. Las claves repetidas indican un error."""
    contenido = leer(ruta)
    exigir(contenido is not None, f"Falta {ruta.name}. Ejecuta primero el guardado.")
    return json.loads(contenido, object_pairs_hook=objeto_unico)


def comprobar_igual(actual, esperado, nombre):
    """Distingue 1, 1.0 y True, incluso dentro de listas y diccionarios."""
    exigir(codificar(actual) == codificar(esperado), f"Revisa {nombre}.json frente a las fuentes.")


def conciliar(lote):
    """Un archivo por lote. Comprueba el balance y el destino de cada registro."""
    # >>> TODO 6.1
    raise NotImplementedError("Completa conciliar en centro/entrega.py.")
    # <<< TODO 6.1


def preparar(lote, documentos):
    """Proyecta el catálogo, ordena las políticas por taller y adjunta la auditoría."""
    # >>> TODO 6.2
    raise NotImplementedError("Completa preparar en centro/entrega.py.")
    # <<< TODO 6.2


def exportar(destino, tareas, paquete):
    """Usa Knowledge Vault para guardar la agenda y las tres salidas en destino."""
    # >>> TODO 6.3
    raise NotImplementedError("Completa exportar en centro/entrega.py.")
    # <<< TODO 6.3


def auditar(destino, tareas, paquete):
    """Reabre los cuatro archivos y devuelve la consulta de Ana sobre lo leído."""
    # >>> TODO 6.4
    raise NotImplementedError("Completa auditar en centro/entrega.py.")
    # <<< TODO 6.4
