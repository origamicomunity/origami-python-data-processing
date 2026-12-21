"""Data Explorer · Unidad 01. Conserva los marcadores y completa un cuerpo por vez."""
import csv
import json

from .contrato import exigir, objeto_unico

COLUMNAS = ("id", "nombre", "modalidad", "nivel", "precio_mxn", "cupos")
CLAVES = ("id", "taller_id", "version", "seccion")


def revisar_columnas(nombres):
    """La cabecera debe ser inequívoca. Las columnas adicionales se conservan."""
    exigir(nombres and all(nombres), "Falta la cabecera o hay una columna sin nombre.")
    exigir(len(set(nombres)) == len(nombres), "Hay columnas repetidas.")
    for campo in COLUMNAS:
        exigir(campo in nombres, f"Falta la columna {campo}.")


def revisar_indice(raiz):
    exigir(isinstance(raiz, dict), "El índice debe ser un objeto.")
    documentos = raiz.get("documentos")
    exigir(isinstance(documentos, list), "Se esperaba una lista en documentos.")
    for i, doc in enumerate(documentos):
        exigir(isinstance(doc, dict), f"documentos[{i}] debe ser un objeto.")
        for clave in CLAVES:
            exigir(isinstance(doc.get(clave), str) and doc[clave].strip(),
                   f"Revisa {clave} en documentos[{i}]. Se necesita texto.")
    return documentos


def unico(registros, campo, valor):
    candidatos = [r for r in registros if r["datos"][campo] == valor]
    exigir(len(candidatos) == 1, f"Se esperaba una coincidencia de {campo} para {valor}.")
    return candidatos[0]


def leer_catalogo(ruta):
    """Lista de entradas con archivo, registro (desde 1) y datos originales."""
    # >>> TODO 1.1
    raise NotImplementedError("Completa leer_catalogo en centro/fuentes.py.")
    # <<< TODO 1.1


def leer_indice(ruta):
    """Lista de entradas con archivo, posicion (desde 0) y datos del documento."""
    # >>> TODO 1.2
    raise NotImplementedError("Completa leer_indice en centro/fuentes.py.")
    # <<< TODO 1.2


def leer_secciones(ruta):
    """Diccionario por encabezado. Cada valor guarda archivo, linea del título y texto."""
    # >>> TODO 1.3
    raise NotImplementedError("Completa leer_secciones en centro/fuentes.py.")
    # <<< TODO 1.3


def rastrear(tarea, carpeta):
    """Reconstruye el recorrido de una tarea de Knowledge Vault sin escribir en disco."""
    # >>> TODO 1.4
    raise NotImplementedError("Completa rastrear en centro/fuentes.py.")
    # <<< TODO 1.4
