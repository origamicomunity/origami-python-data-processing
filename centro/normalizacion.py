"""Data Explorer · Unidad 02. Trabaja en los cuatro bloques sin tocar la fuente."""
import re

from .contrato import exigir


def texto(valor, etiqueta=False):
    """Une las palabras con un espacio. Solo las etiquetas pasan a minúsculas."""
    # >>> TODO 2.1
    raise NotImplementedError("Completa texto en centro/normalizacion.py.")
    # <<< TODO 2.1


def codigo_taller(valor):
    """Acepta T o t y dos dígitos ASCII. Conserva el ancho del código."""
    # >>> TODO 2.2
    raise NotImplementedError("Completa codigo_taller en centro/normalizacion.py.")
    # <<< TODO 2.2


def cantidad(valor, campo):
    """Devuelve un entero o None para un vacío. Señala el campo si el formato falla."""
    # >>> TODO 2.3
    raise NotImplementedError("Completa cantidad en centro/normalizacion.py.")
    # <<< TODO 2.3


def normalizar(entrada):
    """Devuelve archivo, registro, original y datos sin cambiar la entrada CSV."""
    # >>> TODO 2.4
    raise NotImplementedError("Completa normalizar en centro/normalizacion.py.")
    # <<< TODO 2.4
