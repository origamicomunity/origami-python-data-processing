"""Ensayos de la unidad 04 con la agenda y las fuentes del proyecto."""
import argparse

from centro.agenda import consultar
from centro.boveda import recuperar
from centro.documentos import localizar, preparar, preparar_agenda, reunir
from centro.fuentes import leer_catalogo, leer_indice, leer_secciones, unico
from centro.lotes import validar_lote
from explorar import BASE, FUENTES


def referencia(doc):
    return f"{doc['taller_id']} · {doc['id']} v{doc['version']}"


def mostrar(accion, numero=81):
    if accion == "tarea":
        agenda = recuperar(BASE / "muestras/inicio.json")
        tarea = consultar(agenda["tareas"], numero) if agenda else None
        if tarea is None:
            raise ValueError("No se encontró la tarea en la agenda.")
        resultado = preparar_agenda(FUENTES, tarea)
        print(f"{len(resultado['documentos'])} documentos preparados")
        doc = resultado["politica"]
        if doc is None:
            print(f"#{numero} · Sin taller · Sin política asignada")
            return
        fuente = doc["fuente"]
        print(f"#{numero} · {referencia(doc)}")
        print(f"{fuente['archivo']} · línea {fuente['linea']} · {fuente['seccion']}")
        print(doc["texto"])
        return

    secciones = leer_secciones(FUENTES / "politicas.txt")
    if accion == "seccion":
        origen = localizar(secciones, "Materiales")
        print(f"{origen['archivo']} · línea {origen['linea']}")
        print(origen["texto"])
        return
    indice = leer_indice(FUENTES / "indice.json")
    if accion == "ficha":
        doc = preparar(unico(indice, "taller_id", "T03"), secciones)
        posicion = doc["indice"]
        print(referencia(doc))
        print(f"{posicion['archivo']} · documentos[{posicion['posicion']}]")
        print(doc["fuente"]["seccion"])
        print(doc["texto"])
        return
    lote = validar_lote(leer_catalogo(FUENTES / "talleres.csv"))
    docs = reunir(lote["aceptadas"], indice, secciones)
    for doc in docs:
        print(f"{referencia(doc)} · {doc['fuente']['seccion']}")
    print(f"{len(docs)} documentos · {len({d['fuente']['seccion'] for d in docs})} secciones")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["seccion", "ficha", "coleccion", "tarea"])
    parser.add_argument("numero", type=int, nargs="?", default=81)
    args = parser.parse_args()
    try:
        mostrar(args.accion, args.numero)
    except (ValueError, NotImplementedError, OSError) as error:
        parser.exit(1, str(error) + "\n")
