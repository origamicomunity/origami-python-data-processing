"""Comprueba formatos, copias y trazabilidad en datos distintos a los del ejemplo."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from centro.contrato import exigir
from centro.fuentes import leer_catalogo
from centro.normalizacion import texto, codigo_taller, cantidad, normalizar


def error(funcion, *args, campo=None):
    try:
        funcion(*args)
    except ValueError as e:
        if campo:
            exigir(campo in str(e), f"Incluye {campo} en el mensaje de ValueError.")
        return
    raise ValueError(f"{funcion.__name__} debe señalar el formato inválido con ValueError. Revisa {args[0]!r}.")


def comprobar_texto():
    for crudo, limpio in [("  IA\t y  Diseño \n", "IA y Diseño"), ("", ""), (" \t ", ""),
                         ("  C++ /  SQL-2  ", "C++ / SQL-2"), ("Té\u00a0 VERDE", "Té VERDE")]:
        exigir(texto(crudo)==limpio, f"Revisa espacios, signos y mayúsculas en {crudo!r}.")
        exigir(texto(crudo, etiqueta=True)==limpio.lower(),
               "Las etiquetas usan minúsculas. Conserva las tildes y separa las palabras.")
        exigir(texto(limpio)==limpio, "Repetir la limpieza de un nombre no debe cambiarlo.")


def comprobar_codigo():
    for valor, esperado in [(" t01 ", "T01"), ("T00", "T00"), ("\tt92\n", "T92")]:
        exigir(codigo_taller(valor)==esperado, "Recorta solo los extremos y conserva los dos dígitos del ID.")
    for valor in ["", "T", "5", "T3", "T123", "TX8", "T 08", "X09", "T０１", "T01x", "XT01"]:
        error(codigo_taller, valor)


def comprobar_cantidad():
    for s, esperado in [(" 008 ",8), ("-02",-2), ("0",0), ("000",0), ("",None), (" \t ",None)]:
        n = cantidad(s, "precio_mxn")
        exigir(type(n) is type(esperado) and n==esperado,
               f"Para {s!r} esperaba {esperado!r}. Distingue vacío de cero y conserva el signo.")
    for s in ("+", "-", "3.5", "1,5", "2 4", "1_000", "3u", "+2", "９", "--2", "1e3"):
        error(cantidad, s, "cupos", campo="cupos")
    error(cantidad, "$25", "precio_mxn", campo="precio_mxn")


def comprobar_ficha():
    with TemporaryDirectory() as tmp:
        ruta = Path(tmp)/"envío.csv"
        ruta.write_text('id,nombre,modalidad,nivel,precio_mxn,cupos,nota,version\n'
                        'T41,,Virtual,Inicial,100,-2,Hola,01\n'
                        ' t08 , Taller  de IA , ViRTUAL , INICIAL , 0025 , 00 ,"  PC, guía ",02\n',
                        encoding="utf-8")
        originales = leer_catalogo(ruta)
    entrada = originales[1]
    antes = deepcopy(entrada)
    ficha = normalizar(entrada)
    objetivo = {"id":"T08","nombre":"Taller de IA","modalidad":"virtual","nivel":"inicial",
                "precio_mxn":25,"cupos":0,"nota":"  PC, guía ","version":"02"}
    exigir(entrada == antes, "No modifiques el diccionario recibido ni sus datos.")
    exigir(ficha == dict(archivo="envío.csv", registro=2, original=antes["datos"], datos=objetivo),
           "Devuelve archivo, registro, original y datos. Mantén los campos extra y los valores originales.")
    exigir(type(ficha["datos"]["cupos"]) is int and type(ficha["datos"]["precio_mxn"]) is int,
           "Ambas cantidades deben ser enteros cuando hay datos.")
    ficha["datos"]["nombre"] = "Cambio"
    ficha["original"]["id"] = "Otro"
    exigir(entrada == antes and ficha["original"]["nombre"]==antes["datos"]["nombre"] and
           ficha["datos"]["id"]=="T08", "Separa las copias de original, datos y la fila recibida.")
    d = normalizar(originales[0])["datos"]
    exigir(d["nombre"]=="" and d["cupos"]==-2, "No inventes un nombre ni conviertas -2 en cero.")
    entrada["datos"]["cupos"] = ""
    exigir(normalizar(entrada)["datos"]["cupos"] is None, "Los cupos vacíos quedan pendientes, incluso en la ficha.")
    entrada["datos"]["cupos"] = "7.2"
    error(normalizar,entrada,campo="cupos")
    entrada["datos"]["cupos"] = "1"
    entrada["datos"]["id"] = "T8"
    error(normalizar,entrada)


if __name__ == "__main__":
    {"2.1":comprobar_texto,"2.2":comprobar_codigo,"2.3":comprobar_cantidad,"2":comprobar_ficha}[sys.argv[1]]()
