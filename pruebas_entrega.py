"""Variaciones del lote y ensayos sobre una carpeta desechable."""
from copy import deepcopy
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from centro.boveda import recuperar
from centro.contrato import exigir
from centro.entrega import abrir_json, auditar, codificar, conciliar, exportar, preparar
from exportar import agenda_inicial, entradas, preparar_desde


def rechaza(funcion, *args, motivo):
    try:
        funcion(*args)
    except ValueError as error:
        exigir(str(error).strip(), "Explica el fallo mediante un ValueError con mensaje.")
        return
    raise ValueError(motivo)


def muestra():
    def ficha(n, codigo):
        datos = {"id": codigo, "nombre": "Diseño", "modalidad": "virtual", "nivel": "inicial",
                 "precio_mxn": 220, "cupos": 2, "nota": "Solo uso interno"}
        return {"archivo": "otro.csv", "registro": n, "original": {"cupos": "02"}, "datos": datos}

    rechazo = {"archivo": "otro.csv", "registro": 2, "original": {"id": "T77"},
               "motivos": ["Falta nombre", "Negativo en cupos"]}
    lote = {"recibidas": 3, "aceptadas": [ficha(1, "T77"), ficha(3, "T12")], "rechazadas": [rechazo]}
    docs = [{"id": "P-" + codigo, "taller_id": codigo, "version": "009", "texto": "Línea 1\nLínea 2",
             "indice": {"archivo": "indice.json", "posicion": n},
             "fuente": {"archivo": "otro.txt", "seccion": "Acceso", "linea": 5}}
            for n, codigo in enumerate(("T12", "T77"))]
    return lote, docs


def probar_conciliar():
    lote, _ = muestra()
    original = deepcopy(lote)
    r = conciliar(lote)
    exigir(r == {"recibidas": 3, "aceptadas": 2, "rechazadas": 1,
                 "rechazos": [{"archivo": "otro.csv", "registro": 2,
                               "motivos": ["Falta nombre", "Negativo en cupos"]}]},
           "Cuenta filas, conserva todos los motivos por registro y deja fuera la fila original.")
    exigir(lote == original, "Conserva el lote intacto.")
    exigir(conciliar(dict(recibidas=0, aceptadas=[], rechazadas=[])) ==
           dict(recibidas=0, aceptadas=0, rechazadas=0, rechazos=[]), "Un lote vacío también concilia.")
    rechaza(conciliar, dict(lote, recibidas=4), motivo="Comprueba que las dos cantidades sumen recibidas.")
    for registro in (1, 4):
        roto = deepcopy(lote)
        roto["rechazadas"][0]["registro"] = registro
        rechaza(conciliar, roto, motivo="Cada registro del 1 al último debe aparecer exactamente una vez.")
    lote["rechazadas"][0]["motivos"] = []
    rechaza(conciliar, lote, motivo="Cada rechazo necesita al menos un motivo.")


def probar_preparar():
    lote, docs = muestra()
    original = deepcopy((lote, docs))
    esperado = deepcopy(lote["aceptadas"])
    for f in esperado:
        del f["original"], f["datos"]["nota"]
    r = preparar(lote, docs)
    exigir(r == {"catalogo": esperado, "documentos": docs[::-1], "auditoria": conciliar(lote)},
           "Selecciona los seis campos y el origen. Ordena documentos por taller_id siguiendo el catálogo.")
    exigir((lote, docs) == original, "Evita borrar campos o reordenar las listas recibidas.")
    for referencias in (docs[:1], docs + [docs[0]], [docs[0], docs[0]], docs + [dict(docs[0], taller_id="T31")]):
        rechaza(preparar, lote, referencias, motivo="Exige exactamente una política por taller y ninguna ajena.")
    rechaza(preparar, dict(lote, recibidas=9), docs, motivo="Concilia antes de exportar.")
    lote["aceptadas"][0]["datos"]["id"] = "T12"
    rechaza(preparar, lote, [docs[0]], motivo="Comprueba los ID de las aceptadas antes de crear el índice.")


def archivos(destino):
    return {ruta.name: ruta.read_bytes() for ruta in destino.iterdir() if ruta.is_file()}


def probar_exportar(destino):
    lote, docs = muestra()
    paquete = preparar(lote, docs)
    tareas = [dict(id=88, title="Leer", priority="alta", completed=False, taller_id="T77")]
    antes = deepcopy((tareas, paquete))
    exportar(destino, tareas, paquete)
    guardado = archivos(destino)
    exigir(set(guardado) == {"catalogo.json", "documentos.json", "auditoria.json", "agenda.json"},
           "Usa el destino recibido para los cuatro JSON.")
    for nombre, valor in paquete.items():
        texto = guardado[nombre + ".json"].decode("utf-8")
        exigir(texto == codificar(valor), f"Usa codificar para escribir {nombre}.json en UTF-8.")
    agenda = recuperar(destino / "agenda.json")
    exigir(agenda == {"tareas": tareas, "talleres": [f["datos"] for f in paquete["catalogo"]]},
           "Guarda las tareas y los talleres normalizados con guardar_agenda de Knowledge Vault.")
    exportar(destino, tareas, paquete)
    exigir(guardado == archivos(destino), "El mismo lote debe dejar exactamente los mismos archivos.")
    exigir(antes == (tareas, paquete), "Conserva las entradas al exportar.")
    invalidas = [dict(tareas[0], taller_id="T89")]
    rechaza(exportar, destino, invalidas, paquete, motivo="Protege la agenda frente a una referencia rota.")
    exigir(guardado == archivos(destino), "Conserva los datos válidos cuando falla la agenda.")
    paquete["catalogo"][0]["datos"]["precio_mxn"] = 230
    exportar(destino, tareas, paquete)
    exigir(abrir_json(destino / "catalogo.json") == paquete["catalogo"], "Reemplaza el precio al recibir cambios.")
    exigir(archivos(destino)["documentos.json"] == guardado["documentos.json"], "El precio no modifica políticas.")


def probar_auditar(destino):
    lote, docs = muestra()
    otro = preparar(lote, docs)
    exportar(destino, [], otro)
    otro_resultado = auditar(destino, [], otro)
    exigir(otro_resultado["recomendadas"] == ["T77", "T12"], "Repite la consulta con los datos que leíste.")
    tareas, paquete = agenda_inicial(), preparar_desde(entradas())
    exportar(destino, tareas, paquete)
    antes = archivos(destino)
    r = auditar(destino, tareas, paquete)
    exigir([o["cotizacion"]["id"] for o in r["opciones"]] == ["T01", "T02"] and r["recomendadas"] == ["T01"],
           "Consulta dos plazas virtuales de nivel inicial con un presupuesto de 500 MXN.")
    exigir([o["cotizacion"]["total_mxn"] for o in r["opciones"]] == [360, 600],
           "Comprueba los importes de todo el grupo.")
    for nombre, ruta, valor in [
        ("agenda", ("tareas", 0, "title"), "Otra tarea"),
        ("catalogo", (0, "datos", "precio_mxn"), 181),
        ("catalogo", (3, "datos", "cupos"), True),
        ("documentos", (2, "version"), "99"),
        ("auditoria", ("rechazos", 0, "motivos"), ["Otra causa"])
    ]:
        f = destino / (nombre + ".json")
        copia = abrir_json(f)
        parte = copia
        for clave in ruta[:-1]:
            parte = parte[clave]
        parte[ruta[-1]] = valor
        f.write_text(codificar(copia), encoding="utf-8")
        alterados = archivos(destino)
        rechaza(auditar, destino, tareas, paquete, motivo=f"Detecta el cambio en {f.name} al reabrir.")
        exigir(archivos(destino) == alterados, "Auditar solo lee. La discrepancia debe seguir visible.")
        f.write_bytes(antes[f.name])
    (destino / "documentos.json").unlink()
    rechaza(auditar, destino, tareas, paquete, motivo="Indica qué archivo falta antes de consultar.")


if __name__ == "__main__":
    paso = sys.argv[1]
    if paso == "6.1":
        probar_conciliar()
    elif paso == "6.2":
        probar_preparar()
    else:
        with TemporaryDirectory() as carpeta:
            destino = Path(carpeta) / "otra carpeta"
            (probar_exportar if paso == "6.3" else probar_auditar)(destino)
