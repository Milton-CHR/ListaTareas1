import json
from datetime import datetime
from modelo.tarea import Tarea


class Controlador:
    """Gestiona la lógica de las tareas."""

    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, titulo, descripcion):
        """Agrega una nueva tarea."""
        tarea = Tarea(titulo, descripcion)
        self.tareas.append(tarea)

    def obtener_tareas(self):
        return self.tareas

    def obtener_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            return self.tareas[indice]
        return None

    def guardar(self):
        """Guarda las tareas en un archivo JSON."""
        data = []

        for t in self.tareas:
            data.append({
                "titulo": t.titulo,
                "descripcion": t.descripcion,
                "completada": t.completada,
                "fecha": t.fecha.isoformat()
            })

        with open("tareas.json", "w") as f:
            json.dump(data, f, indent=4)

    def cargar(self):
        """Carga las tareas desde el archivo JSON."""
        try:
            with open("tareas.json", "r") as f:
                data = json.load(f)

            for item in data:
                tarea = Tarea(item["titulo"], item["descripcion"])
                tarea.completada = item["completada"]
                tarea.fecha = datetime.fromisoformat(item["fecha"])
                self.tareas.append(tarea)

        except FileNotFoundError:
            pass
    
    def eliminar_tarea(self, indice):
        """Elimina una tarea por índice."""
        if 0 <= indice < len(self.tareas):
            del self.tareas[indice]