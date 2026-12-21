# Data Explorer · Guía de verificación

Extrae el ZIP en una carpeta nueva. Abre una terminal en `data-explorer` junto a esta guía. Usa Python 3.11 o posterior y la biblioteca estándar. En Windows puedes usar `py -3` en lugar de `python3`.

## Primero revisa lo que recibiste

    python3 exportar.py auditar

Esta operación reconstruye el resultado esperado desde las muestras y compara las cuatro salidas de `datos/entrega`. Lee la agenda, el catálogo, las políticas y la auditoría. Al final consulta los datos recuperados del disco.

    6 recibidas = 4 aceptadas + 2 rechazadas
    talleres.csv · registro 5 · Negativo en cupos
    talleres.csv · registro 6 · Falta nombre
    5 tareas · 4 talleres · 4 políticas
    Con cupo · T01, T02
    Con 500 MXN · T01

Si algo difiere, conserva la copia y revisa el archivo indicado antes de volver a escribir. La comparación comprueba coherencia con las fuentes incluidas. Una modificación simultánea de las fuentes y las salidas requeriría contrastarlas con el proveedor.

## Después reproduce el lote

En una copia de trabajo ejecuta dos veces el guardado y vuelve a auditar.

    python3 exportar.py guardar
    python3 exportar.py guardar
    python3 exportar.py auditar

El catálogo debe seguir teniendo cuatro ID diferentes. Comprueba que la tarea 81 apunte a T03 y la 72 conserve el vínculo vacío. Las dos referencias a Acceso corresponden a ediciones distintas.

## Reutiliza los datos

- `agenda.json` conserva las tareas y los talleres en el formato de Knowledge Vault.
- `catalogo.json` contiene fichas con archivo, registro y los seis campos normalizados dentro de datos.
- `documentos.json` reúne las políticas completas, incluida la ubicación del pasaje y la versión de texto.
- `auditoria.json` conserva los conteos y las causas de cada rechazo.

Desde una consola de Python abierta en esta carpeta, cambia solo el presupuesto del grupo.

```python
from pathlib import Path
from centro.entrega import abrir_json
from centro.consultas import consultar_catalogo

destino = Path("datos/entrega")
fichas = abrir_json(destino / "catalogo.json")
docs = abrir_json(destino / "documentos.json")
r = consultar_catalogo(fichas, docs, "virtual", "inicial", 2, 600)
print(r["recomendadas"])
```

El resultado esperado es `['T01', 'T02']`. El nuevo límite alcanza exactamente para las dos plazas de Agentes.
