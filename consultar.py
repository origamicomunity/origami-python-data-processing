"""Consulta el catálogo de Data Explorer desde la terminal, sin reservar plazas."""
import argparse

from centro.consultas import buscar, cargar, consultar_catalogo, cotizar, criterios
from explorar import FUENTES


def resumen(c):
    cupo = "Con cupo" if c["disponible"] else "Cupo insuficiente"
    costo = "Dentro del presupuesto" if c["en_presupuesto"] else "Supera el presupuesto"
    return (f"{c['id']} · {c['precio_mxn']} × {c['personas']} = {c['total_mxn']} MXN"
            f" · {cupo} · {costo}")


def mostrar(args):
    if args.accion == "criterios":
        print(*criterios(args.modalidad, args.nivel, args.personas), sep=" · ")
        return
    fichas, documentos = cargar(FUENTES)
    if args.accion == "cotizar":
        print(resumen(cotizar(fichas, args.codigo, args.personas, args.presupuesto)))
        return
    pedido = args.modalidad, args.nivel, args.personas
    if args.accion == "buscar":
        opciones = buscar(fichas, *pedido)
        print("Con cupo · " + (", ".join(f["datos"]["id"] for f in opciones) or "Ningún taller"))
        return
    resultado = consultar_catalogo(fichas, documentos, *pedido, args.presupuesto)
    for opcion in resultado["opciones"]:
        doc = opcion["politica"]
        print(resumen(opcion["cotizacion"]))
        print(f"  {doc['id']} v{doc['version']} · {doc['fuente']['seccion']}")
    if not resultado["opciones"]:
        print("Sin talleres para esos criterios y ese grupo.")
    print("Recomendadas · " + (", ".join(resultado["recomendadas"]) or "Ninguna"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    acciones = parser.add_subparsers(dest="accion", required=True)
    for nombre in ("criterios", "buscar", "cotizar", "consulta"):
        sub = acciones.add_parser(nombre)
        if nombre == "cotizar":
            sub.add_argument("codigo")
        else:
            sub.add_argument("modalidad")
            sub.add_argument("nivel")
        sub.add_argument("personas", type=int)
        if nombre in ("cotizar", "consulta"):
            sub.add_argument("presupuesto", type=int, help="MXN para todo el grupo")
    try:
        mostrar(parser.parse_args())
    except (ValueError, NotImplementedError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
