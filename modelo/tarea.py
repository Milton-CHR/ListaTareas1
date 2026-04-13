from datetime import datetime


class Tarea:
    """Representa una tarea con título, descripción, fecha y estado."""

    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha = datetime.now()
        self.completada = False

    def marcar_completada(self):
        """Alterna el estado de la tarea."""
        self.completada = not self.completada

    def resumen(self):
        """Devuelve un resumen corto de la tarea."""
        estado = "✔" if self.completada else "✘"
        return f"{self.titulo} {estado}"