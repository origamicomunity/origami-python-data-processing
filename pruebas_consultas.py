"""Casos independientes del orden, los nombres y los precios de la muestra."""
from copy import deepcopy
import sys

from centro.consultas import buscar, cargar, consultar_catalogo, cotizar, criterios
from centro.contrato import exigir
from explorar import FUENTES


def rechaza(funcion, *args, motivo):
    try:
        funcion(*args)
    except ValueError as error:
        exigir(str(error).strip(), "Describe el motivo al lanzar ValueError.")
        return
    raise ValueError(motivo)


def ficha(numero, precio, plazas, modo="virtual", nivel="inicial"):
    return {"archivo": "otros.csv", "registro": numero, "original": {"precio_mxn": str(precio)},
            "datos": {"id": f"T{numero}", "nombre": "Diseño", "modalidad": modo, "nivel": nivel,
                      "precio_mxn": precio, "cupos": plazas}}


def catalogo():
    return [ficha(92, 135, 3), ficha(18, 1, 2), ficha(51, 8, 5, nivel="avanzado"),
            ficha(60, 0, 4), ficha(44, 49, 6, "mixta"), ficha(36, 10, 0)]


def probar_criterios():
    exigir(criterios(" VIRTUAL ", " Nivel  INICIAL\t", 3) == ("virtual", "nivel inicial", 3),
           "Usa texto con etiqueta=True para ambas etiquetas y devuelve una tupla con el grupo.")
    exigir(criterios("Mixta", "Nuevo", 1) == ("mixta", "nuevo", 1),
           "Una etiqueta nueva puede ser válida aunque ningún taller la ofrezca.")
    for valor in ("", " \t", None, 1):
        rechaza(criterios, valor, "inicial", 1, motivo="La modalidad debe ser texto con contenido.")
        rechaza(criterios, "virtual", valor, 1, motivo="El nivel debe ser texto con contenido.")
    for n in (True, 0, -1, 2.0, "2"):
        rechaza(criterios, "virtual", "inicial", n, motivo=f"Rechaza personas={n!r} con ValueError.")


def probar_buscar():
    filas = catalogo()
    antes = deepcopy(filas)
    exigir(buscar(iter(filas), " Virtual ", "INICIAL", 3) == [antes[0], antes[3]],
           "Conserva fichas completas y en orden, incluye el cupo justo y el taller gratuito.")
    exigir(buscar(filas, "virtual", "avanzado", 1) == [antes[2]], "Comprueba el nivel y la modalidad a la vez.")
    exigir(buscar(filas, "mixta", "inicial", 6) == [antes[4]], "Prueba una modalidad diferente.")
    exigir(buscar(filas, "virtual", "inicial", 7) == [] and buscar([], "mixta", "inicial", 1) == [],
           "Cuando ningún taller admite al grupo devuelve una lista vacía.")
    rechaza(buscar, [], "virtual", "inicial", 0, motivo="Valida el pedido incluso con un catálogo vacío.")
    exigir(filas == antes, "Buscar no consume plazas ni recorta las fichas.")


def probar_cotizar():
    filas = catalogo()
    antes = deepcopy(filas)
    for codigo, n, limite, precio, plazas, dinero in [
        ("t92", 3, 405, 135, True, True), ("T92", 3, 404, 135, True, False),
        (" T18 ", 3, 9, 1, False, True), ("T36", 2, 0, 10, False, False),
        ("T60", 1, 0, 0, True, True)
    ]:
        real = cotizar(filas, codigo, n, limite)
        esperado = dict(id=codigo.strip().upper(), personas=n, precio_mxn=precio,
                        total_mxn=n*precio, disponible=plazas, en_presupuesto=dinero)
        exigir(real == esperado, f"Para {codigo}, {n} personas y {limite} MXN esperaba {esperado}.")
        exigir(real["disponible"] is plazas and real["en_presupuesto"] is dinero,
               "Devuelve dos valores booleanos independientes.")
    for codigo in ("T99", "T9", None):
        rechaza(cotizar, filas, codigo, 1, 10, motivo="Revisa el código y exige una coincidencia.")
    rechaza(cotizar, filas + [filas[0]], "T92", 1, 200, motivo="Dos fichas del mismo ID son ambiguas.")
    for valor in (True, -1, "1", 2.0):
        rechaza(cotizar, filas, "T92", 1, valor, motivo="El presupuesto debe ser un entero no negativo.")
        rechaza(cotizar, filas, "T92", valor, 10, motivo="Valida el tamaño del grupo al cotizar.")
    rechaza(cotizar, filas, "T92", 0, 10, motivo="El grupo necesita al menos una persona.")
    exigir(filas == antes, "Cotizar deja las fichas intactas.")


def probar_consulta():
    filas, docs = cargar(FUENTES)
    docs.reverse()
    antes = deepcopy((filas, docs))
    for limite, ids in [(359, []), (360, ["T01"]), (599, ["T01"]), (600, ["T01", "T02"])]:
        r = consultar_catalogo(filas, docs, " VIRTUAL ", "Inicial", 2, limite)
        opciones = [{"cotizacion": cotizar(filas, codigo, 2, limite), "politica": doc}
                    for codigo, doc in [("T01", antes[1][3]), ("T02", antes[1][2])]]
        exigir(r == {"opciones": opciones, "recomendadas": ids},
               f"Con {limite} MXN conserva T01 y T02 con su política por taller_id. Se recomiendan {ids}.")
    exigir(consultar_catalogo(filas, docs, "virtual", "inicial", 7, 600)
           == {"opciones": [], "recomendadas": []}, "Devuelve ambas listas vacías cuando falten plazas.")
    rechaza(consultar_catalogo, filas, docs, "virtual", "inicial", 7, -1,
            motivo="Valida el presupuesto también cuando no haya opciones.")
    for vinculos in (docs[:-1], docs + [docs[-1]]):
        rechaza(consultar_catalogo, filas, vinculos, "virtual", "inicial", 2, 0,
                motivo="Comprueba que cada opción tenga exactamente una política, incluso fuera de presupuesto.")
    exigir((filas, docs) == antes, "Consultar conserva tanto las fichas como los documentos.")
    otras = catalogo()
    politica = dict(docs[0], taller_id="T44")
    pedido = consultar_catalogo(otras, [politica], "mixta", "inicial", 4, 196)
    exigir(pedido == {"opciones": [{"cotizacion": cotizar(otras, "T44", 4, 196), "politica": politica}],
                      "recomendadas": ["T44"]}, "Usa las colecciones recibidas y busca políticas solo para las opciones.")


if __name__ == "__main__":
    {"5.1": probar_criterios, "5.2": probar_buscar, "5.3": probar_cotizar, "5": probar_consulta}[sys.argv[1]]()
