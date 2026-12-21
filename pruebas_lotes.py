"""Pruebas independientes de los seis registros visibles en el catálogo."""
from copy import deepcopy
from inspect import isgenerator
import sys
from unittest.mock import patch

from centro.contrato import exigir
from centro.normalizacion import normalizar
from centro.lotes import motivos, revisar, recorrer, validar_lote, rechazar


def fila(n, codigo, **cambios):
    datos = dict(id=codigo, nombre="  IA   y Datos ", modalidad=" VIRTUAL ", nivel=" Inicial ",
                 precio_mxn="030", cupos="01", nota="  Sin tocar  ", version="02")
    return dict(archivo="otra sede.csv", registro=n, datos=datos | cambios)


def muestra():
    return [fila(14, " t41 ", cupos="-2", nombre=" "), fila(19, "T41", cupos="00"),
            fila(22, "T5"), fila(24, " t41 ", cupos="12"), fila(25, "T79", precio_mxn=""),
            fila(27, "T79", precio_mxn="0"), fila(32, "T12", cupos="1.5"), fila(34, "T65")]


def probar_motivos():
    base = normalizar(fila(1, "T07"))["datos"]
    for cambios, esperados in [
        (dict(precio_mxn=0, cupos=0, nota=""), []),
        (dict(nombre="", modalidad="", nivel="", precio_mxn=None, cupos=None),
         ["Falta nombre", "Falta modalidad", "Falta nivel", "Falta precio_mxn", "Falta cupos"]),
        (dict(precio_mxn=-1, cupos=-2), ["Negativo en precio_mxn", "Negativo en cupos"]),
        (dict(modalidad="", precio_mxn=None, cupos=-1),
         ["Falta modalidad", "Falta precio_mxn", "Negativo en cupos"]),
    ]:
        datos = base | cambios
        antes = datos.copy()
        exigir(motivos(datos) == esperados, f"Para {cambios} se esperaba {esperados}. Revisa el orden y los ceros.")
        exigir(datos == antes, "motivos no debe reparar ni modificar los datos.")


def probar_fila():
    entrada = fila(17, " t08 ", precio_mxn="0")
    antes = deepcopy(entrada)
    exigir(revisar(entrada) == ("aceptadas", normalizar(entrada)), "Devuelve la ficha completa ya normalizada.")
    exigir(antes == entrada, "Conserva la entrada original.")
    mala = fila(20, "T09", nombre=" ", cupos="-1")
    esperado = rechazar(mala, ["Falta nombre", "Negativo en cupos"])
    exigir(revisar(mala) == esperado, "Conserva ambos motivos en un solo rechazo con su procedencia.")
    for entrada in [fila(4, "T1"), fila(7, "T56", cupos="1.2"), fila(8, "T55", precio_mxn="$5")]:
        try:
            normalizar(entrada)
        except ValueError as error:
            esperado = rechazar(entrada, [str(error)])
        else:
            raise ValueError("Revisa el control de formatos de la unidad 02.")
        resultado = revisar(entrada)
        exigir(resultado == esperado, "Captura el ValueError de normalizar y conserva su mensaje como único motivo.")
        resultado[1]["original"]["id"] = "Otro"
        exigir(entrada["datos"]["id"] != "Otro", "Usa rechazar para guardar una copia de las celdas.")
    with patch("centro.lotes.normalizar", side_effect=RuntimeError("prueba")):
        try:
            revisar(fila(1, "T12"))
        except RuntimeError:
            return
    raise ValueError("Captura solo ValueError. Un fallo del programa debe quedar visible.")


def probar_generador():
    filas = muestra()
    antes = deepcopy(filas)
    consumidas = []

    def fuente():
        for f in filas:
            consumidas.append(f["registro"])
            yield f

    serie = recorrer(fuente())
    exigir(isgenerator(serie) and not consumidas, "Usa yield y espera a que se solicite la primera decisión.")
    for i, entrada in enumerate(filas):
        esperado = rechazar(entrada, ["ID duplicado"]) if i == 3 else revisar(entrada)
        exigir(next(serie, None) == esperado, f"Revisa el registro {entrada['registro']}. Solo reserva el primer ID válido.")
        exigir(len(consumidas) == i+1, "Entrega cada decisión antes de leer la fila siguiente.")
    exigir(next(serie, None) is None and filas == antes, "No agregues filas ni cambies los originales.")
    exigir(list(recorrer([])) == [], "Un lote vacío no produce decisiones.")
    a, b = recorrer(filas[1:2]), recorrer(filas[1:2])
    exigir(next(a)[0] == next(b)[0] == "aceptadas", "El conjunto de IDs pertenece a un solo recorrido.")


def probar_lote():
    filas = muestra()
    antes = deepcopy(filas)
    esperado = {"recibidas": len(filas), "aceptadas": [], "rechazadas": []}
    for destino, ficha in recorrer(iter(filas)):
        esperado[destino].append(ficha)
    informe = validar_lote(iter(filas))
    exigir(informe == esperado, "Cuenta cada fila una vez y conserva las fichas completas, en orden, en su destino.")
    exigir(len(informe["aceptadas"]) == 3 and len(informe["rechazadas"]) == 5, "Revisa el balance de la muestra.")
    exigir(validar_lote(iter(filas)) == esperado and filas == antes, "Repetir con un iterador nuevo debe dar el mismo informe.")
    exigir(validar_lote(iter(())) == dict(recibidas=0, aceptadas=[], rechazadas=[]), "Un lote vacío también tiene informe.")
    for grupo in (filas[1:2], filas[:1], filas[::-1]):
        r = validar_lote(iter(grupo))
        exigir(r["recibidas"] == len(grupo) == len(r["aceptadas"])+len(r["rechazadas"]), "Faltan filas o se contaron dos veces.")
    exigir(validar_lote(reversed(filas))["aceptadas"][-1]["registro"] == 24, "Al invertir el orden cambia la primera T41 válida.")
    informe["rechazadas"][0]["original"]["id"] = "Cambio"
    informe["aceptadas"][0]["datos"]["cupos"] = 99
    exigir(filas == antes, "El informe comparte celdas con la fuente.")


if __name__ == "__main__":
    {"3.1": probar_motivos, "3.2": probar_fila, "3.3": probar_generador, "3": probar_lote}[sys.argv[1]]()
