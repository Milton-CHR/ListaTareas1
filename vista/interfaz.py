import tkinter as tk


class Interfaz:
    def __init__(self, controlador):
        self.ctrl = controlador
        self.seleccion_actual = None

        self.root = tk.Tk()
        self.root.title("Tareas")
        self.root.geometry("450x400")

        # GRID PRINCIPAL (50/50 real)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # ===== IZQUIERDA =====
        self.frame_izq = tk.Frame(self.root)
        self.frame_izq.grid(row=0, column=0, sticky="nsew")

        self.frame_izq.grid_rowconfigure(0, weight=1)
        self.frame_izq.grid_columnconfigure(0, weight=1)

        self.frame_lista = tk.Frame(self.frame_izq)
        self.frame_lista.grid(row=0, column=0, sticky="nsew")

        # ===== DERECHA =====
        self.frame_der = tk.Frame(self.root)
        self.frame_der.grid(row=0, column=1, sticky="nsew")

        self.frame_der.grid_rowconfigure(0, weight=1)
        self.frame_der.grid_columnconfigure(0, weight=1)

        # TEXT controlado
        self.txt_desc = tk.Text(self.frame_der, width=1, height=1)
        self.txt_desc.grid(row=0, column=0, sticky="nsew")

        # ===== MENÚ =====
        barra_menu = tk.Menu(self.root)

        menu_tareas = tk.Menu(barra_menu, tearoff=0)
        menu_tareas.add_command(label="Nueva tarea", command=self.agregar_tarea)
        menu_tareas.add_command(label="Completar tarea", command=self.completar)
        menu_tareas.add_command(label="Eliminar tarea", command=self.eliminar)
        menu_tareas.add_separator()
        menu_tareas.add_command(label="Salir", command=self.root.quit)

        barra_menu.add_cascade(label="Tareas", menu=menu_tareas)
        self.root.config(menu=barra_menu)

        self.actualizar_lista()

    def actualizar_lista(self):
        """Refresca la lista visual."""
        for widget in self.frame_lista.winfo_children():
            widget.destroy()

        for i, tarea in enumerate(self.ctrl.obtener_tareas()):
            self.crear_item_tarea(i, tarea)

    def crear_item_tarea(self, idx, tarea):
        """Crea un elemento visual de tarea en la lista."""
        frame_item = tk.Frame(self.frame_lista, bd=1, relief="solid", padx=5, pady=5)
        frame_item.pack(fill="x", padx=2, pady=2)

        estado = "✔" if tarea.completada else "✘"

        lbl_titulo = tk.Label(
            frame_item,
            text=f"{tarea.titulo} {estado}",
            font=("Arial", 12, "bold")
        )
        lbl_titulo.pack(anchor="w")

        desc_corta = tarea.descripcion.split("\n")[0][:30]

        lbl_info = tk.Label(
            frame_item,
            text=f"{tarea.fecha.date()} - {desc_corta}",
            font=("Arial", 9)
        )
        lbl_info.pack(anchor="w")

        # eventos click
        for widget in (frame_item, lbl_titulo, lbl_info):
            widget.bind("<Button-1>", lambda e, i=idx: self.seleccionar(i))

    def seleccionar(self, idx):
        """Selecciona una tarea y muestra su detalle."""
        self.seleccion_actual = idx

        tarea = self.ctrl.obtener_tarea(idx)

        self.txt_desc.delete("1.0", tk.END)
        self.txt_desc.insert(tk.END, tarea.descripcion)

    def agregar_tarea(self):
        """Agrega tarea desde el texto."""
        texto = self.txt_desc.get("1.0", "end").strip()

        if not texto:
            print("texto vacío")
            return

        titulo = texto.split("\n")[0]
        descripcion = texto

        self.ctrl.agregar_tarea(titulo, descripcion)
        self.ctrl.guardar()

        self.txt_desc.delete("1.0", "end")
        self.actualizar_lista()

    def completar(self):
        """Marca como completada la tarea seleccionada."""
        if self.seleccion_actual is None:
            print("selecciona una tarea")
            return

        tarea = self.ctrl.obtener_tarea(self.seleccion_actual)
        tarea.marcar_completada()

        self.ctrl.guardar()
        self.actualizar_lista()

    def eliminar(self):
        """Elimina la tarea seleccionada."""
        if self.seleccion_actual is None:
            print("selecciona una tarea")
            return

        self.ctrl.eliminar_tarea(self.seleccion_actual)
        self.ctrl.guardar()

        self.seleccion_actual = None
        self.txt_desc.delete("1.0", tk.END)

        self.actualizar_lista()

    def ejecutar(self):
        """Inicia la interfaz gráfica."""
        self.root.mainloop()