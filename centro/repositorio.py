"""Knowledge Vault · Unidad 03. Sustituye solo los raise de los cuatro bloques."""
from .agenda import completar_por_id, consultar as buscar_por_id


class RepositorioTareas:
    """Recibe un objeto con leer() y guardar(documento). El medio se elige fuera."""

    def __init__(self, almacen):
        """Conserva el objeto en self.almacen. Todavía no leas ni guardes."""
        self.almacen = almacen

    def consultar(self, identificador):
        """Lee la versión actual y devuelve una copia de la tarea o None."""
        doc = self.almacen.leer()
        if doc is None:
            return None
        return buscar_por_id(doc["tareas"], identificador)

    def completar(self, identificador):
        """Devuelve sin agenda, ausente, ya hecha o completada. Guarda solo al cambiar."""
        doc = self.almacen.leer()
        if doc is None:
            return "sin agenda"
        actual, estado = completar_por_id(doc["tareas"], identificador)
        if estado == "completada":
            self.almacen.guardar({"tareas": actual, "talleres": doc["talleres"]})
        return estado


def procesar_turno(repo, identificadores):
    """Por cada ID llama a completar y luego a consultar. Devuelve las líneas en orden."""
    lineas = []
    for n in identificadores:
        estado = repo.completar(n)
        tarea = repo.consultar(n)
        detalle = "—"
        if tarea is not None:
            detalle = "Hecha" if tarea["completed"] else "Pendiente"
        lineas.append(f"#{n} · {estado} · {detalle}")
    return lineas
