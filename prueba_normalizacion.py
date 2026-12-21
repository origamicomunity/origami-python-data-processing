"""Prueba personal. Usa una copia nueva y justifica tus decisiones en una frase."""
from centro.normalizacion import normalizar

entrada = {
    "archivo": "invitados.csv",
    "registro": 12,
    "datos": {
        "id": " t07 ", "nombre": "  IA   y  Diseño ",
        "modalidad": " VIRTUAL ", "nivel": "Inicial",
        "precio_mxn": "000", "cupos": " ", "nota": "  No recortar  "
    }
}

ficha = normalizar(entrada)
# Sustituye el raise por comprobaciones del código, nombre, precio, cupos y nota.
# Modifica ficha["datos"]["cupos"] y verifica que el original y la entrada siguen intactos.
# Explica por qué no puedes anunciar que ya se agotaron los cupos de este taller.
raise NotImplementedError("Faltan tus comprobaciones y tu explicación.")
