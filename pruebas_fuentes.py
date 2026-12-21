"""Casos diferentes de los de la guía. Solo se ejecutan sobre datos temporales."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from copy import deepcopy

from centro import fuentes as f
from centro.contrato import exigir


def invalido(funcion, *args):
    try:
        funcion(*args)
    except ValueError:
        return
    raise ValueError(f"{funcion.__name__} debe rechazar esta estructura con ValueError.")


def escribir(ruta, contenido):
    ruta.write_text(contenido, encoding="utf-8")
    return ruta


CAB = "id,nombre,modalidad,nivel,precio_mxn,cupos,nota\n"
CSV = CAB + 'T09,"Datos, hoy",virtual,inicial, 025 ,03,"a\nb"\nT07,,a,b,2,-1,c\n'
DOC = {"id":"D7", "taller_id":"T07", "version":"003", "seccion":"Guía"}
DOC2 = dict(DOC, id="D9", taller_id="T09", seccion="Fin", otra=12)
JSON = json.dumps({"documentos":[DOC, DOC2]}, ensure_ascii=False)
TXT = "## Guía\n  Línea inicial  \n\nSegunda\n## Fin\nDatos de mañana\n"


def csv(base):
    ruta = escribir(base/"otro.csv", CSV)
    datos = f.leer_catalogo(ruta)
    esperados = [dict(zip(CAB.strip().split(","), campos)) for campos in
                 [("T09","Datos, hoy","virtual","inicial"," 025 ","03","a\nb"),
                  ("T07","","a","b","2","-1","c")]]
    exigir(datos == [{"archivo":ruta.name,"registro":i,"datos":d} for i,d in enumerate(esperados, 1)],
           "Revisa las comillas, el salto dentro de la celda y el número de registro. Mantén todos los campos como texto.")
    exigir(f.leer_catalogo(escribir(ruta,CAB)) == [], "Una cabecera válida puede llegar sin registros.")
    for caso in ("", CAB.replace("cupos","plazas"), CAB.replace("nota","id"), CAB+"a,b\n", CAB+"a,b,c,d,e,f,g,h\n"):
        invalido(f.leer_catalogo, escribir(ruta,caso))


def indice(base):
    ruta = escribir(base/"guía.json", JSON)
    exigir(f.leer_indice(ruta) == [dict(archivo=ruta.name,posicion=i,datos=d) for i,d in enumerate([DOC,DOC2])],
           "Empieza en la posición cero y conserva la versión textual y las claves extra.")
    exigir(f.leer_indice(escribir(ruta,'{"documentos":[]}')) == [], "Una lista vacía es válida.")
    for caso in ('{','[]','{}','{"documentos":1}','{"documentos":[{}]}','{"documentos":[],"documentos":[]}',
                 json.dumps({"documentos":[dict(DOC,version=3)]})):
        invalido(f.leer_indice, escribir(ruta,caso))


def texto(base):
    ruta = escribir(base/"días.txt", TXT)
    exigir(f.leer_secciones(ruta) == {
        "Guía":dict(archivo=ruta.name,linea=1,texto="  Línea inicial  \n\nSegunda"),
        "Fin":dict(archivo=ruta.name,linea=5,texto="Datos de mañana")},
        "Conserva espacios y líneas vacías. Cuenta también los encabezados. Incluye la última sección.")
    exigir(f.leer_secciones(escribir(ruta,"## A\n## B\n"))["A"]["texto"]=="",
           "Una sección sin cuerpo se conserva con texto vacío.")
    for caso in ("", "nota\n## A\nhola", "##    \n", "## A\nB\n## A\nC"):
        invalido(f.leer_secciones, escribir(ruta,caso))


def mision(base):
    tarea = dict(id=115, title="Práctica", taller_id="T09")
    exigir(f.rastrear(dict(tarea,taller_id=None),base) is None,
           "Una tarea sin taller termina el recorrido antes de abrir archivos.")
    a=escribir(base/"talleres.csv", CSV)
    b=escribir(base/"indice.json", JSON)
    c=escribir(base/"politicas.txt", TXT)
    antes=deepcopy(tarea)
    esperado=dict(taller=f.leer_catalogo(a)[0], documento=f.leer_indice(b)[1], seccion=f.leer_secciones(c)["Fin"])
    exigir(f.rastrear(tarea,base)==esperado and tarea==antes,
           "Cruza el ID con taller_id y la sección con el encabezado. Conserva el origen y la tarea inicial.")
    exigir([p.read_text(encoding="utf-8") for p in (a,b,c)]==[CSV,JSON,TXT], "No reescribas las fuentes.")
    invalido(f.rastrear, dict(tarea,taller_id="T99"),base)
    for ruta, malo, bien in [(a,CSV+"T09,Copia,m,n,1,2,x\n",CSV),
                             (b,json.dumps({"documentos":[DOC]}),JSON),
                             (b,json.dumps({"documentos":[DOC2,DOC2]}),JSON),(c,"## Otro\nnota",TXT)]:
        escribir(ruta,malo)
        invalido(f.rastrear,tarea,base)
        escribir(ruta,bien)


if __name__ == "__main__":
    with TemporaryDirectory() as carpeta:
        {"1.1":csv, "1.2":indice, "1.3":texto, "1":mision}[sys.argv[1]](Path(carpeta))
