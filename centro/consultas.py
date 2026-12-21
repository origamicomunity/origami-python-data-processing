"""Data Explorer · Unidad 05. Consulta las fichas sin modificar cupos ni fuentes."""
from .contrato import exigir
from .documentos import reunir
from .fuentes import leer_catalogo, leer_indice, leer_secciones, unico
from .lotes import validar_lote
from .normalizacion import codigo_taller, texto


def cargar(carpeta):
    """Recupera en memoria los dos resultados que construiste en las unidades 01 a 04."""
    aceptadas = validar_lote(leer_catalogo(carpeta / "talleres.csv"))["aceptadas"]
    indice = leer_indice(carpeta / "indice.json")
    secciones = leer_secciones(carpeta / "politicas.txt")
    return aceptadas, reunir(aceptadas, indice, secciones)


def criterios(modalidad, nivel, personas):
    """Devuelve (modalidad, nivel, personas) con dos etiquetas limpias y un entero positivo."""
    # >>> TODO 5.1
    raise NotImplementedError("Completa criterios en centro/consultas.py.")
    # <<< TODO 5.1


def buscar(aceptadas, modalidad, nivel, personas):
    """Devuelve las fichas completas que cumplen las tres condiciones en orden."""
    # >>> TODO 5.2
    raise NotImplementedError("Completa buscar en centro/consultas.py.")
    # <<< TODO 5.2


def cotizar(aceptadas, codigo, personas, presupuesto):
    """Calcula id, personas, precio_mxn, total_mxn, disponible y en_presupuesto."""
    # >>> TODO 5.3
    raise NotImplementedError("Completa cotizar en centro/consultas.py.")
    # <<< TODO 5.3


def consultar_catalogo(aceptadas, documentos, modalidad, nivel, personas, presupuesto):
    """Devuelve opciones con su cotizacion y politica, y los ID de las recomendadas."""
    # >>> TODO 5.4
    raise NotImplementedError("Completa consultar_catalogo en centro/consultas.py.")
    # <<< TODO 5.4
