from controlador.controlador_tareas import Controlador
from vista.interfaz import Interfaz


def main():
    ctrl = Controlador()
    ctrl.cargar()

    app = Interfaz(ctrl)
    app.ejecutar()


if __name__ == "__main__":
    main()