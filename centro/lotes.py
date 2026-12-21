"""Data Explorer · Unidad 03. Completa los cuatro bloques, de uno en uno."""
from .normalizacion import normalizar


def rechazar(entrada, causas):
    """Conserva la evidencia incluso si no se pudo construir una ficha."""
    return "rechazadas", {
        "archivo": entrada["archivo"],
        "registro": entrada["registro"],
        "original": entrada["datos"].copy(),
        "motivos": causas,
    }


def motivos(datos):
    """Reúne los campos ausentes y las cantidades negativas de una ficha limpia."""
    # >>> TODO 3.1
    raise NotImplementedError("Completa motivos en centro/lotes.py.")
    # <<< TODO 3.1


def revisar(entrada):
    """Devuelve un par (destino, ficha) para una fila del lector de la unidad 01."""
    # >>> TODO 3.2
    raise NotImplementedError("Completa revisar en centro/lotes.py.")
    # <<< TODO 3.2


def recorrer(entradas):
    """Genera una decisión por fila. El primer ID válido del lote conserva su lugar."""
    # >>> TODO 3.3
    raise NotImplementedError("Completa recorrer en centro/lotes.py.")
    # <<< TODO 3.3


def validar_lote(entradas):
    """Cuenta las recibidas y reúne aceptadas y rechazadas en una sola pasada."""
    # >>> TODO 3.4
    raise NotImplementedError("Completa validar_lote en centro/lotes.py.")
    # <<< TODO 3.4
