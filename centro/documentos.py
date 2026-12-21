"""Data Explorer · Unidad 04. Prepara las políticas sin modificar sus fuentes."""
from .contrato import exigir
from .fuentes import leer_catalogo, leer_indice, leer_secciones, unico
from .lotes import validar_lote


def localizar(secciones, titulo):
    """Busca el encabezado exacto y exige contenido. Conserva el texto recibido."""
    # >>> TODO 4.1
    raise NotImplementedError("Completa localizar en centro/documentos.py.")
    # <<< TODO 4.1


def preparar(entrada, secciones):
    """Reúne identidad, taller, origen en el índice, fuente y texto de la política."""
    # >>> TODO 4.2
    raise NotImplementedError("Completa preparar en centro/documentos.py.")
    # <<< TODO 4.2


def reunir(aceptadas, indice, secciones):
    """Prepara una política por taller admitido, en el orden del lote."""
    # >>> TODO 4.3
    raise NotImplementedError("Completa reunir en centro/documentos.py.")
    # <<< TODO 4.3


def preparar_agenda(carpeta, tarea):
    """Devuelve los documentos preparados y la política vinculada a la tarea."""
    # >>> TODO 4.4
    raise NotImplementedError("Completa preparar_agenda en centro/documentos.py.")
    # <<< TODO 4.4
