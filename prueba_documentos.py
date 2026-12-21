"""Prueba personal. Trabaja en memoria y deja intactas las fuentes."""
from centro.documentos import preparar_agenda
from centro.agenda import consultar
from centro.boveda import recuperar
from explorar import BASE, FUENTES

agenda = recuperar(BASE / "muestras/inicio.json")
a = preparar_agenda(FUENTES, consultar(agenda["tareas"], 49))["politica"]
b = preparar_agenda(FUENTES, consultar(agenda["tareas"], 63))["politica"]

# Sustituye el raise por comprobaciones con assert y una explicación breve.
# 1. Verifica que las dos políticas comparten fuente y texto.
# 2. Compara los pares (id, version) y los talleres. ¿Cuál usa la versión "03"?
# 3. Cambia solo a["fuente"]["linea"] en memoria. Comprueba que b y una
#    lectura nueva de la tarea 49 conservan la línea original.
# Explica por qué agrupar las políticas por el texto perdería información.
raise NotImplementedError("Faltan las comprobaciones y tu explicación.")
