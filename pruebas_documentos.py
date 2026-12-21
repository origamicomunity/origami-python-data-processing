"""Comprueba documentos con otras ediciones, encabezados y talleres."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from centro.contrato import exigir
from centro.documentos import localizar, preparar, preparar_agenda, reunir


def debe_fallar(funcion, *args, motivo):
    try:
        funcion(*args)
    except ValueError as error:
        exigir(str(error).strip(), "Explica la incidencia con un mensaje de ValueError.")
        return
    raise ValueError(motivo)


def fuentes():
    return {
        "Acceso": {"archivo": "becas.txt", "linea": 2, "texto": "Otra regla."},
        "Acceso libre": {"archivo": "becas.txt", "linea": 8, "texto": "  Trae tu ID.\n\n  Llega a las 8.  "},
    }


def entrada(taller="T42", version="007", posicion=3):
    return {"archivo": "otra guia.json", "posicion": posicion,
            "datos": {"id": "BEC-A", "taller_id": taller, "version": version,
                      "seccion": "Acceso libre", "nota": "Solo para el proveedor"}}


def probar_localizar():
    secciones = fuentes()
    antes = deepcopy(secciones)
    for titulo in ("Acceso libre", "Acceso"):
        exigir(localizar(secciones, titulo) == antes[titulo],
               "Usa el título exacto y conserva archivo, línea del encabezado y texto completo.")
    exigir(secciones == antes, "Conserva las secciones originales.")
    for titulo in ("acceso", "Acc", "Acceso "):
        debe_fallar(localizar, secciones, titulo, motivo="Un título parecido no identifica la sección.")
    for blanco in ("", "  \n\t "):
        debe_fallar(localizar, {"Sala": {"archivo":"a.txt","linea":1,"texto":blanco}}, "Sala",
                    motivo="Un encabezado sin instrucciones necesita revisión.")


def probar_preparar():
    item, secciones = entrada(), fuentes()
    antes = deepcopy((item, secciones))
    doc = preparar(item, secciones)
    esperado = {"id":"BEC-A", "version":"007", "taller_id":"T42",
                "indice":{"archivo":"otra guia.json", "posicion":3},
                "fuente":{"archivo":"becas.txt", "seccion":"Acceso libre", "linea":8},
                "texto":antes[1]["Acceso libre"]["texto"]}
    exigir(doc == esperado, "Revisa las seis claves de la ficha, los dos orígenes, los ceros y el texto exacto.")
    doc["fuente"]["linea"] = 99
    doc["indice"]["posicion"] = 0
    exigir((item, secciones) == antes, "Crea diccionarios nuevos para la fuente y el índice.")
    debe_fallar(preparar, item, {}, motivo="Falta la sección citada en el índice.")


def probar_reunir():
    aceptadas = [{"datos":{"id":"T17", "precio_mxn":20}}, {"datos":{"id":"T42", "precio_mxn":30}}]
    indice = [entrada(), entrada("T17", "01", 0), entrada("T58", "03", 1)]
    indice[-1]["datos"]["seccion"] = "Fuera del catálogo"
    secciones = fuentes()
    antes = deepcopy((aceptadas, indice, secciones))
    docs = reunir(iter(aceptadas), indice, secciones)
    exigir(docs == [preparar(indice[1], secciones), preparar(indice[0], secciones)],
           "Conserva el orden de los talleres aceptados y las dos versiones que comparten sección.")
    docs[0]["fuente"]["linea"] = 42
    exigir(docs[1]["fuente"]["linea"] == 8 and (aceptadas, indice, secciones) == antes,
           "Las fichas y los originales deben ser independientes.")
    exigir(reunir([], indice, secciones) == [], "Un lote sin aceptadas debe producir una lista vacía.")
    debe_fallar(reunir, aceptadas, indice[:1], secciones, motivo="Falta la política del taller T17.")
    debe_fallar(reunir, aceptadas, indice+[entrada("T17","02",4)], secciones,
                motivo="Hay dos políticas activas para T17. No elijas por posición.")
    debe_fallar(reunir, aceptadas, [entrada(), entrada("T17","007",0)], secciones,
                motivo="La misma edición (id, version) aparece asignada a dos talleres.")


def probar_agenda():
    with TemporaryDirectory() as tmp:
        carpeta = Path(tmp)
        csv = carpeta/"talleres.csv"
        txt = carpeta/"politicas.txt"
        indice = carpeta/"indice.json"
        csv.write_text("id,nombre,modalidad,nivel,precio_mxn,cupos\n"
                       " t17 ,Color,Virtual,Inicial,90,0\nT58,Papel,virtual,inicial,10,-2\n"
                       "T42,Luz,virtual,inicial,30,4\n", encoding="utf-8")
        items = [entrada()["datos"], entrada("T17","01")["datos"]]
        indice.write_text(json.dumps({"documentos":items}), encoding="utf-8")
        txt.write_text("## Otros\nAviso.\n## Acceso libre\nDía 1.\n\nDía 2.", encoding="utf-8")
        originales = {p.name:p.read_bytes() for p in carpeta.iterdir()}
        tarea = {"id":102, "taller_id":"T42"}
        r = preparar_agenda(carpeta, tarea)
        exigir(set(r)=={"documentos","politica"}, "Devuelve documentos y politica.")
        docs = r["documentos"]
        exigir([d["taller_id"] for d in docs] == ["T17","T42"], "Reutiliza el validador y solo sus aceptadas.")
        exigir(r["politica"] == docs[1] and docs[1]["version"]=="007" and docs[1]["indice"]["posicion"]==0
               and docs[1]["fuente"]["linea"]==3 and docs[1]["texto"]=="Día 1.\n\nDía 2.",
               "Vincula por taller_id y comprueba la versión, el encabezado y los párrafos.")
        exigir(preparar_agenda(carpeta, {"taller_id":None}) == {"documentos":docs, "politica":None},
               "Sin taller conserva la colección y deja la política en None.")
        debe_fallar(preparar_agenda, carpeta, {"taller_id":"T58"}, motivo="Una tarea con un taller rechazado requiere revisión.")
        exigir({p.name:p.read_bytes() for p in carpeta.iterdir()} == originales, "La preparación solo lee las fuentes.")
        csv.write_text(csv.read_text(encoding="utf-8").replace(",90,",",250,"), encoding="utf-8")
        exigir(preparar_agenda(carpeta,tarea) == r, "Cambiar el precio no cambia un documento.")
        txt.write_text("## Acceso libre\nDía 1.\n\nDía 2.", encoding="utf-8")
        nuevo = preparar_agenda(carpeta,tarea)["politica"]
        exigir(nuevo["fuente"]["linea"] == 1 and nuevo["texto"] == docs[1]["texto"],
               "Al mover la sección actualiza su línea y conserva el contenido.")
        txt.write_text("## Otros\nAviso.",encoding="utf-8")
        debe_fallar(preparar_agenda,carpeta,tarea,motivo="La sección ausente debe producir ValueError.")


if __name__ == "__main__":
    {"4.1":probar_localizar, "4.2":probar_preparar, "4.3":probar_reunir, "4":probar_agenda}[sys.argv[1]]()
