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
PASOS = ("1.1", "1.2", "1.3", "1")
ARCHIVOS = {"fuentes":"centro/fuentes.py", "explorar":"explorar.py",
            "inicio":"muestras/inicio.json", "csv":"fuentes/talleres.csv",
            "indice":"fuentes/indice.json", "texto":"fuentes/politicas.txt"}
for nombre in ("__init__", "agenda", "colecciones", "tareas", "archivos", "boveda", "contrato"):
    ARCHIVOS[nombre] = f"centro/{nombre}.py"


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
    if not lab and (len(args)!=1 or args[0] not in (*PASOS,"entorno")):
        raise ValueError("Usa python comprobar.py entorno, 1.1, 1.2, 1.3, 1 o lab 01.1 … 01.8 / extra01.")
    registro = json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.is_file() else {}
    with TemporaryDirectory() as d:
        copia=Path(d)
        archivos={lab:"labs/"+lab+".py"} if lab else ARCHIVOS
        huellas=copiar(copia,archivos)
        if args==["entorno"]:
            entorno(copia)
            print("✓ Knowledge Vault listo. La tarea 81 apunta a T03 y la 72 no tiene taller.")
            return 0
        if not lab:
            copiar(copia, {"pruebas":"pruebas_fuentes.py"})
        huella=huellas.pop(lab or "fuentes")
        pasos=("lab-"+lab,) if lab else PASOS[:PASOS.index(args[0])+1]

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
