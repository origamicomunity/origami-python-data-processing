"""Ensayos de la unidad 02. Solo lee muestras y muestra el resultado en la terminal."""
import argparse
from centro.normalizacion import texto, codigo_taller, cantidad, normalizar
from centro.fuentes import leer_catalogo, rastrear, unico
from centro.agenda import consultar
from centro.boveda import recuperar
from explorar import BASE, FUENTES


def mostrar(accion):
    if accion == "texto":
        print(texto("  Introducción   a   IA  "))
        print(texto("  ViRTUAL  ", etiqueta=True))
    elif accion == "codigo":
        for valor in (" t03 ", "T07", "T3"):
            try:
                print(codigo_taller(valor))
            except ValueError:
                print(f"{valor} · revisar código")
    elif accion == "cantidad":
        for valor in ("08", "", "0", "-2", "2.5"):
            try:
                print(f"{valor!r} → {cantidad(valor, 'cupos')!r}")
            except ValueError:
                print(f"{valor!r} → revisar cupos")
    elif accion == "catalogo":
        for entrada in leer_catalogo(FUENTES / "talleres.csv"):
            d = normalizar(entrada)["datos"]
            print(f"{d['id']} · {d['nombre']!r} · cupos {d['cupos']!r}")
    else:
        # El código recuperado de la agenda decide qué registro del nuevo envío usar.
        agenda = recuperar(BASE / "muestras/inicio.json")
        if not agenda:
            raise ValueError("Falta la muestra de Knowledge Vault. Revisa la entrega de la unidad 01.")
        tarea = consultar(agenda["tareas"], 81)
        if tarea is None or not tarea["taller_id"]:
            raise ValueError("Revisa el taller de la tarea 81 en muestras/inicio.json.")
        evidencia = rastrear(tarea, FUENTES)
        filas = [normalizar(f) for f in leer_catalogo(FUENTES / "turno.csv")]
        ficha = unico(filas, "id", tarea["taller_id"])
        origen, datos = ficha["original"], ficha["datos"]
        doc = evidencia["documento"]["datos"]
        print(f"#{tarea['id']} · {ficha['archivo']} · registro {ficha['registro']}")
        print(f"{origen['id']!r} → {datos['id']} · {datos['nombre']} · {datos['modalidad']} · {datos['nivel']}")
        print(f"Precio {datos['precio_mxn']} MXN · cupos {origen['cupos']!r} → {datos['cupos']}")
        print(f"{doc['id']} v{doc['version']} · {doc['seccion']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["texto","codigo","cantidad","catalogo","turno"])
    try:
        mostrar(parser.parse_args().accion)
    except (ValueError, NotImplementedError, OSError) as error:
        parser.exit(1, str(error) + "\n")
