"""Abre los archivos del curso en modo de lectura, incluso desde otra carpeta."""
import argparse
from pathlib import Path
from centro.agenda import consultar
from centro.boveda import recuperar
from centro.fuentes import leer_catalogo, leer_indice, leer_secciones, rastrear

BASE = Path(__file__).resolve().parent
FUENTES = BASE / "fuentes"


def mostrar(accion, numero=81):
    if accion == "csv":
        filas = leer_catalogo(FUENTES / "talleres.csv")
        print(f"{len(filas)} registros")
        for f in filas:
            d = f["datos"]
            print(f"{f['registro']} · {d['id']} · {d['nombre']} · {d['cupos']}")
    elif accion == "json":
        for f in leer_indice(FUENTES / "indice.json"):
            d = f["datos"]
            print(f"documentos[{f['posicion']}] · {d['taller_id']} · {d['id']} v{d['version']}")
    elif accion == "texto":
        for nombre, s in leer_secciones(FUENTES / "politicas.txt").items():
            print(f"Línea {s['linea']} · {nombre}")
    else:
        agenda = recuperar(BASE / "muestras/inicio.json")
        if not agenda:
            raise ValueError("Falta la muestra de Knowledge Vault.")
        tarea = consultar(agenda["tareas"], numero)
        if tarea is None:
            raise ValueError("No existe esa tarea.")
        print(f"#{numero} · {tarea['title']} · {tarea['taller_id'] or 'Sin taller'}")
        if accion == "agenda":
            return
        origen = rastrear(tarea, FUENTES)
        if origen is None:
            print("No hay taller que rastrear.")
            return
        f, j, s = (origen[k] for k in ("taller", "documento", "seccion"))
        d = j["datos"]
        print(f"{f['archivo']} · registro {f['registro']} · {f['datos']['nombre']}")
        print(f"{j['archivo']} · documentos[{j['posicion']}] · {d['id']} v{d['version']}")
        print(f"{s['archivo']} · línea {s['linea']} · {d['seccion']}")
        print(s["texto"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["agenda", "csv", "json", "texto", "rastrear"])
    parser.add_argument("numero", type=int, nargs="?", default=81)
    args = parser.parse_args()
    try:
        mostrar(args.accion, args.numero)
    except (OSError, ValueError, NotImplementedError) as e:
        parser.exit(1, str(e) + "\n")
