"""Prueba personal. Modifica solo datos de ejemplo en memoria."""
from centro.fuentes import leer_catalogo
from centro.lotes import validar_lote
from explorar import FUENTES

filas = leer_catalogo(FUENTES / "reenvio.csv")
informe = validar_lote(iter(filas))

# Reemplaza el raise por comprobaciones con assert.
# 1. Reconcilia las recibidas con ambos destinos. ¿Cuántas filas tienen dos motivos?
# 2. Comprueba que se admitieron los registros 1 y 5, incluido el taller sin plazas.
# 3. Invierte las filas con reversed(filas) y vuelve a validar.
#    Localiza T03 en los dos informes y compara sus cupos y sus registros de origen.
# Explica en un comentario por qué cambió T03 y qué decisión pedirías al proveedor.
raise NotImplementedError("Faltan tus comprobaciones y tu explicación.")
