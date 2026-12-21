"""Data Explorer · Exportación, auditoría de solo lectura y entrega reproducible."""
import argparse
from zipfile import ZIP_DEFLATED, ZipFile

from centro.boveda import recuperar
from centro.contrato import exigir
from centro.documentos import reunir
from centro.entrega import SALIDAS, auditar, conciliar, exportar, preparar
from centro.fuentes import leer_catalogo, leer_indice, leer_secciones
from centro.lotes import validar_lote
from explorar import BASE, FUENTES

DESTINO = BASE / "datos" / "entrega"


def entradas():
    return validar_lote(leer_catalogo(FUENTES / "talleres.csv"))


def preparar_desde(lote):
    indice = leer_indice(FUENTES / "indice.json")
    secciones = leer_secciones(FUENTES / "politicas.txt")
    documentos = reunir(lote["aceptadas"], indice, secciones)
    return preparar(lote, documentos)


def agenda_inicial():
    agenda = recuperar(BASE / "muestras" / "inicio.json")
    exigir(agenda is not None, "Falta la agenda de muestra.")
    return agenda["tareas"]


def mostrar_balance(informe):
    print(f"{informe['recibidas']} recibidas = {informe['aceptadas']} aceptadas + "
          f"{informe['rechazadas']} rechazadas")
    for caso in informe["rechazos"]:
        print(f"{caso['archivo']} · registro {caso['registro']} · {' / '.join(caso['motivos'])}")


def empaquetar():
    """Incluye exclusivamente el código necesario, las muestras y los resultados auditados."""
    modulos = ("__init__", "agenda", "colecciones", "tareas", "archivos", "boveda", "contrato",
               "fuentes", "normalizacion", "lotes", "documentos", "consultas", "entrega")
    rutas = ["ENTREGA.md", "explorar.py", "consultar.py", "exportar.py", "muestras/inicio.json",
             "fuentes/talleres.csv", "fuentes/indice.json", "fuentes/politicas.txt"]
    rutas.extend(f"centro/{modulo}.py" for modulo in modulos)
    rutas.extend(f"datos/entrega/{nombre}.json" for nombre in ("agenda", *SALIDAS))
    for nombre in rutas:
        ruta = BASE / nombre
        exigir(ruta.resolve() == ruta and ruta.is_file(), f"Revisa {nombre} antes de entregar.")
    archivo = BASE / "data-explorer.zip"
    numero = 1
    while archivo.exists():
        numero += 1
        archivo = BASE / f"data-explorer-{numero}.zip"
    with ZipFile(archivo, "x", compression=ZIP_DEFLATED) as z:
        for nombre in rutas:
            z.write(BASE / nombre, "data-explorer/" + nombre)
    return archivo


def ejecutar(accion):
    lote = entradas()
    if accion == "balance":
        mostrar_balance(conciliar(lote))
        return
    paquete = preparar_desde(lote)
    if accion == "preparar":
        print("Catálogo · " + ", ".join(f["datos"]["id"] for f in paquete["catalogo"]))
        print("Políticas · " + ", ".join(f"{d['id']} v{d['version']}" for d in paquete["documentos"]))
        return
    tareas = agenda_inicial()
    if accion == "guardar":
        exportar(DESTINO, tareas, paquete)
        print("datos/entrega · agenda.json · catalogo.json · documentos.json · auditoria.json")
        return
    resultado = auditar(DESTINO, tareas, paquete)
    mostrar_balance(paquete["auditoria"])
    print(f"{len(tareas)} tareas · {len(paquete['catalogo'])} talleres · {len(paquete['documentos'])} políticas")
    print("Con cupo · " + ", ".join(o["cotizacion"]["id"] for o in resultado["opciones"]))
    print("Con 500 MXN · " + ", ".join(resultado["recomendadas"]))
    if accion == "entregar":
        print("Entrega verificada · " + empaquetar().name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", choices=["balance", "preparar", "guardar", "auditar", "entregar"])
    try:
        ejecutar(parser.parse_args().accion)
    except (ValueError, OSError, NotImplementedError) as error:
        parser.error(str(error))
