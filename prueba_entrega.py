"""Tu ensayo personal · trabaja únicamente en la carpeta temporal."""
from pathlib import Path
from tempfile import TemporaryDirectory

from centro.entrega import abrir_json, auditar, codificar, exportar
from exportar import agenda_inicial, entradas, preparar_desde

tareas = agenda_inicial()
paquete = preparar_desde(entradas())
with TemporaryDirectory() as carpeta:
    destino = Path(carpeta)
    exportar(destino, tareas, paquete)
    # Sustituye el raise. Abre catalogo.json con abrir_json y sube un peso el
    # precio de T01 solo en esta copia. Guarda el JSON con codificar y UTF-8.
    # Asegúrate de que auditar lance ValueError y de que el cambio siga en disco.
    # Exporta de nuevo y comprueba que las opciones con cupo sean T01 y T02.
    # Explica por qué el balance de filas por sí solo no detecta el cambio.
    raise NotImplementedError("Completa tu ensayo personal de auditoría.")
