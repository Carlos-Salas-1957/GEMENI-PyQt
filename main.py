# main.py
import sys
from PyQt6.QtWidgets import QApplication
from interfaz import VentanaPrincipal


def lanzar_app():
    app = QApplication(sys.argv)

    # Creamos la instancia de la clase que vive en interfaz.py
    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    lanzar_app()