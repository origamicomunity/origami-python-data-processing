"""Comprueba el archivo guardado en una copia temporal y comunica solo el resultado."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent
REGISTRO = BASE / ".curso/resultados.json"
LABS = json.loads((BASE / "laboratorios.json").read_text(encoding="utf-8"))
MODULOS = {"1": "fuentes", "2": "normalizacion", "3": "lotes", "4": "documentos", "5": "consultas", "6": "entrega"}
PASOS = {u: (u+".1", u+".2", u+".3", u) for u in MODULOS}
ARCHIVOS = {"fuentes":"centro/fuentes.py", "explorar":"explorar.py",
            "inicio":"muestras/inicio.json", "csv":"fuentes/talleres.csv",
            "indice":"fuentes/indice.json", "texto":"fuentes/politicas.txt"}
for nombre in ("__init__", "agenda", "colecciones", "tareas", "archivos", "boveda", "contrato"):
    ARCHIVOS[nombre] = f"centro/{nombre}.py"
NUEVOS = {"normalizacion":"centro/normalizacion.py", "limpiar":"limpiar.py", "turno02":"fuentes/turno.csv"}
LOTES = {"lotes":"centro/lotes.py", "validar":"validar.py", "reenvio03":"fuentes/reenvio.csv"}
DOCUMENTOS = {"documentos":"centro/documentos.py", "documentar":"documentar.py"}
CONSULTAS = {"consultas":"centro/consultas.py", "consultar":"consultar.py"}
ENTREGA = {"entrega":"centro/entrega.py", "exportar":"exportar.py", "guia06":"ENTREGA.md"}


def copiar(copia, archivos):
    huellas = {}
    for nombre, ruta in archivos.items():
        original = BASE / ruta
        if original.resolve() != original or not original.is_file():
            raise ValueError(f"Revisa {ruta}.")
        destino = copia / ruta
        destino.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(original, destino)
        huellas[nombre] = hashlib.sha256(destino.read_bytes()).hexdigest()
    return huellas


def ejecutar(copia, *args):
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", "-X", "warn_default_encoding",
                        "-W", "error::EncodingWarning", *args], cwd=copia,
                       capture_output=True, encoding="utf-8", timeout=8)
    if r.returncode:
        error = (r.stderr or r.stdout or "Error durante el ensayo").strip().splitlines()
        raise ValueError(error[-1][:350] if error else "Revisa tu código.")
    return r.stdout.removesuffix("\n")


def entorno(copia):
    if sys.version_info < (3,11):
        raise ValueError("Necesitas Python 3.11 o posterior.")
    if (ejecutar(copia,"explorar.py","agenda","81") != "#81 · Revisar diseño · T03" or
            ejecutar(copia,"explorar.py","agenda","72") != "#72 · Revisar diseño · Sin taller"):
        raise ValueError("Revisa las tareas #81 y #72 de muestras/inicio.json y los módulos de Knowledge Vault.")


def probar(copia, paso, lab):
    if lab:
        salida = ejecutar(copia,"labs/"+lab+".py")
        if salida != LABS[lab]:
            raise ValueError(f"Esperaba {LABS[lab]!r}. Recibí {salida[:180]!r}.")
        return
    if paso.startswith("6"):
        if ejecutar(copia, "pruebas_entrega.py", paso):
            raise ValueError("Devuelve los datos y deja la impresión para exportar.py.")
        if paso == "6":
            esperado = [
                "6 recibidas = 4 aceptadas + 2 rechazadas",
                "talleres.csv · registro 5 · Negativo en cupos",
                "talleres.csv · registro 6 · Falta nombre",
                "5 tareas · 4 talleres · 4 políticas",
                "Con cupo · T01, T02",
                "Con 500 MXN · T01"
            ]
            for _ in range(2):
                ejecutar(copia, "exportar.py", "guardar")
                if ejecutar(copia, "exportar.py", "auditar").splitlines() != esperado:
                    raise ValueError("Reabre el lote, justifica los dos rechazos y comprueba las opciones de Ana.")
            if ejecutar(copia, "exportar.py", "entregar").splitlines() != esperado + ["Entrega verificada · data-explorer.zip"]:
                raise ValueError("Revisa la entrega antes de empaquetar.")
        return
    if paso.startswith("5"):
        if ejecutar(copia, "pruebas_consultas.py", paso):
            raise ValueError("Devuelve resultados y deja la impresión para consultar.py.")
        if paso == "5":
            salida = ejecutar(copia, "consultar.py", "consulta", "virtual", "inicial", "2", "500")
            if salida.splitlines() != [
                "T01 · 180 × 2 = 360 MXN · Con cupo · Dentro del presupuesto",
                "  POL-P v03 · Acceso",
                "T02 · 300 × 2 = 600 MXN · Con cupo · Supera el presupuesto",
                "  POL-A v01 · Acceso",
                "Recomendadas · T01"
            ]:
                raise ValueError("Verifica las dos cotizaciones, sus políticas y la recomendación con 500 MXN.")
        return
    if paso.startswith("4"):
        if ejecutar(copia, "pruebas_documentos.py", paso):
            raise ValueError("Devuelve las fichas y deja la impresión para documentar.py.")
        if paso == "4":
            salida = ejecutar(copia, "documentar.py", "tarea", "81")
            if salida != ("4 documentos preparados\n#81 · T03 · POL-D v02\n"
                          "politicas.txt · línea 3 · Materiales\nTrae tu computadora.\n"
                          "El taller incluye los datos de práctica."):
                raise ValueError("Comprueba la relación de la tarea 81 con Materiales y sus dos instrucciones.")
            if ejecutar(copia,"documentar.py","tarea","72") != "4 documentos preparados\n#72 · Sin taller · Sin política asignada":
                raise ValueError("La tarea 72 no tiene taller. Conserva la colección sin asignarle política.")
        return
    if paso.startswith("3"):
        if ejecutar(copia,"pruebas_lotes.py",paso):
            raise ValueError("Devuelve tus decisiones y deja la impresión para validar.py.")
        if paso == "3":
            salida = ejecutar(copia,"validar.py","catalogo")
            if salida != ("6 recibidas · 4 aceptadas · 2 rechazadas\nCatálogo · T01, T02, T03, T04\n"
                          "talleres.csv · registro 5 · Negativo en cupos\ntalleres.csv · registro 6 · Falta nombre\n"
                          "#81 · T03 · 8 cupos · POL-D v02"):
                raise ValueError("Revisa el balance del catálogo, ambos rechazos y la relación con la tarea 81.")
            reenvio = ejecutar(copia,"validar.py","reenvio").splitlines()
            if (reenvio[:2] != ["5 recibidas · 2 aceptadas · 3 rechazadas", "Catálogo · T03, T07"]
                    or len(reenvio)!=5 or "cupos" not in reenvio[2]
                    or reenvio[3:] != ["reenvio.csv · registro 3 · ID duplicado",
                                      "reenvio.csv · registro 4 · Falta nombre / Negativo en cupos"]):
                raise ValueError("Revisa el reenvío. T07 puede volver corregido y T03 ya fue admitido.")
        return
    if paso.startswith("2"):
        if ejecutar(copia,"pruebas_normalizacion.py",paso):
            raise ValueError("Devuelve resultados y deja la impresión para limpiar.py.")
        if paso == "2":
            salida = ejecutar(copia,"limpiar.py","turno")
            if salida != ("#81 · turno.csv · registro 2\n' t03 ' → T03 · Datos · presencial · inicial\n"
                          "Precio 100 MXN · cupos ' 08 ' → 8\nPOL-D v02 · Materiales"):
                raise ValueError("Comprueba la tarea 81, el registro original, los cupos y la versión de la política.")
            if ejecutar(copia,"limpiar.py","catalogo").splitlines()[-2:] != ["T05 · 'Edición' · cupos -2", "T06 · '' · cupos 4"]:
                raise ValueError("Conserva los casos pendientes del catálogo para la unidad 03.")
        return
    if ejecutar(copia,"pruebas_fuentes.py",paso):
        raise ValueError("Devuelve los datos en vez de imprimir desde centro/fuentes.py.")
    if paso=="1":
        entorno(copia)
        salida = ejecutar(copia,"explorar.py","rastrear","81")
        if salida != ("#81 · Revisar diseño · T03\ntalleres.csv · registro 3 · Datos\n"
                      "indice.json · documentos[0] · POL-D v02\npoliticas.txt · línea 3 · Materiales\n"
                      "Trae tu computadora.\nEl taller incluye los datos de práctica."):
            raise ValueError("Revisa la traza completa de la 81 con las tres fuentes originales.")
        for n in (49,63,72):
            ejecutar(copia,"explorar.py","rastrear",str(n))


def main(args):
    lab = args[1] if len(args)==2 and args[0]=="lab" and args[1] in LABS else None
    unidad = args[0].split(".")[0] if args else ""
    pasos_unidad = PASOS.get(unidad, ())
    if not lab and (len(args)!=1 or args[0] not in (*pasos_unidad,"entorno")):
        raise ValueError("Usa python comprobar.py entorno, un reto (por ejemplo 6.1), una misión (1 a 6) o lab 06.1 … 06.8 / extra06.")
    registro = json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.is_file() else {}
    with TemporaryDirectory() as d:
        copia=Path(d)
        archivos = ARCHIVOS | NUEVOS if unidad == "2" else ARCHIVOS
        if unidad == "3":
            archivos = ARCHIVOS | {"normalizacion": NUEVOS["normalizacion"]} | LOTES
        if unidad == "4":
            archivos = ARCHIVOS | {"normalizacion": NUEVOS["normalizacion"], "lotes": LOTES["lotes"]} | DOCUMENTOS
        if unidad in ("5", "6"):
            archivos = ARCHIVOS | {"normalizacion": NUEVOS["normalizacion"], "lotes": LOTES["lotes"],
                                   "documentos": DOCUMENTOS["documentos"]} | CONSULTAS
        if unidad == "6":
            archivos = archivos | ENTREGA
        if lab:
            archivos = {lab:"labs/"+lab+".py"}
        huellas=copiar(copia,archivos)
        if args==["entorno"]:
            entorno(copia)
            print("✓ Knowledge Vault listo. La tarea 81 apunta a T03 y la 72 no tiene taller.")
            return 0
        if not lab:
            copiar(copia, {"pruebas":f"pruebas_{MODULOS[unidad]}.py"})
        huella=huellas.pop(lab or MODULOS[unidad])
        pasos=("lab-"+lab,) if lab else pasos_unidad[:pasos_unidad.index(args[0])+1]

        def anotar(paso, fallo):
            registro[paso] = dict(ok=not fallo, huella=huella, dependencias=huellas,
                                  pendientes=[fallo] if fallo else [],
                                  intentos=registro.get(paso,{}).get("intentos",0)+1)

        for paso in pasos:
            fallo=""
            try:
                probar(copia,paso,lab)
            except subprocess.TimeoutExpired:
                fallo="La prueba tardó demasiado. Comprueba los bucles y llamadas a input."
            except (ValueError,OSError) as e:
                fallo=str(e).removeprefix("ValueError: ").removeprefix("NotImplementedError: ") or "Revisa el resultado."
                if fallo.startswith("EncodingWarning:"):
                    fallo="Indica encoding al abrir el archivo."
            anotar(paso,fallo)
            if fallo:
                if paso!=pasos[-1]:
                    anotar(pasos[-1],f"Revisa primero el reto {paso}. {fallo}")
                break
    REGISTRO.parent.mkdir(exist_ok=True)
    tmp=REGISTRO.with_suffix(".tmp")
    tmp.write_text(json.dumps(registro,ensure_ascii=False),encoding="utf-8")
    tmp.replace(REGISTRO)
    print(f"{paso} · {fallo}" if fallo else f"✓ {paso} · Superado")
    return int(bool(fallo))


if __name__=="__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        sys.exit(str(e))
