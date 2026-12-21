"""Repite con #49 y #63. Cambia una expectativa para comprobar que la prueba detecta el fallo."""
from explorar import BASE, FUENTES, consultar, recuperar, rastrear

agenda = recuperar(BASE / "muestras/inicio.json")
a, b = (consultar(agenda["tareas"], i) for i in (49, 63))
assert a["title"] == b["title"]
primera, segunda = (rastrear(t, FUENTES) for t in (a, b))
# Sustituye el raise por tres assert. Compara los talleres, los ID de documento
# y el texto que comparten. Explica por qué los dos documentos siguen siendo distintos.
raise NotImplementedError("Faltan tus comprobaciones y tu explicación.")
