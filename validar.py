"""Ensayos de la unidad 03 sobre las fuentes públicas de Data Explorer."""
import argparse

from centro.agenda import consultar
from centro.boveda import recuperar
from centro.fuentes import leer_catalogo, rastrear, unico
from centro.lotes import motivos, revisar, recorrer, validar_lote
from centro.normalizacion import normalizar
from explorar import BASE, FUENTES


def detalle(ficha):
    return f"{ficha['archivo']} · registro {ficha['registro']} · " + " / ".join(ficha["motivos"])


def resumen(informe):
    aceptadas = informe["aceptadas"]
    rechazadas = informe["rechazadas"]
    print(f"{informe['recibidas']} recibidas · {len(aceptadas)} aceptadas · {len(rechazadas)} rechazadas")
    print("Catálogo · " + ", ".join(f["datos"]["id"] for f in aceptadas))
    for ficha in rechazadas:
        print(detalle(ficha))


def mostrar(accion):
    archivo = "talleres.csv" if accion in ("catalogo", "repetir") else "reenvio.csv"
    filas = leer_catalogo(FUENTES / archivo)
    if accion == "reglas":
        for fila in filas[-2:]:
            datos = normalizar(fila)["datos"]
            print(datos["id"], "·", motivos(datos))
    elif accion == "fila":
        for fila in (filas[1], filas[-1]):
            destino, ficha = revisar(fila)
            if destino == "rechazadas":
                print(detalle(ficha))
            else:
                print(f"Registro {ficha['registro']} · {ficha['datos']['id']} aceptada")
    elif accion == "pasos":
        decisiones = recorrer(iter(filas))
        for destino, ficha in decisiones:
            estado = "aceptada" if destino == "aceptadas" else "rechazada"
            print(f"{ficha['registro']} · {ficha['original']['id']!r} · {estado}")
        print(next(decisiones, "Fin del lote"))
    elif accion == "repetir":
        primero = validar_lote(iter(filas))
        segundo = validar_lote(iter(filas))
        print("Mismo informe:", primero == segundo)
        print("Talleres en el segundo informe:", len(segundo["aceptadas"]))
    else:
        informe = validar_lote(iter(filas))
        resumen(informe)
        if accion == "catalogo":
            agenda = recuperar(BASE / "muestras/inicio.json")
            tarea = consultar(agenda["tareas"], 81) if agenda else None
            if not tarea or not tarea["taller_id"]:
                raise ValueError("Revisa la tarea 81 de Knowledge Vault.")
            taller = unico(informe["aceptadas"], "id", tarea["taller_id"])["datos"]
            doc = rastrear(tarea, FUENTES)["documento"]["datos"]
            print(f"#{tarea['id']} · {taller['id']} · {taller['cupos']} cupos · {doc['id']} v{doc['version']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["reglas", "fila", "pasos", "catalogo", "reenvio", "repetir"])
    try:
        mostrar(parser.parse_args().accion)
    except (ValueError, NotImplementedError, OSError) as error:
        parser.exit(1, str(error) + "\n")
