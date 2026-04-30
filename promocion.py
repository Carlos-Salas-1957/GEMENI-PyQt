from PyQt6.QtWidgets import QDialog, QHBoxLayout, QPushButton
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtCore import QSize, Qt


class DialogoPromocion(QDialog):
    def __init__(self, color_blanco, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Coronación")
        self.setWindowModality(Qt.WindowModality.ApplicationModal)  # Bloquea el tablero hasta elegir
        self.resultado = "q"  # Por defecto Dama

        layout = QHBoxLayout(self)
        color_letra = "w" if color_blanco else "b"
        opciones = [
            ("Q", "q"), ("R", "r"), ("B", "b"), ("N", "n")
        ]

        for nombre, codigo in opciones:
            btn = QPushButton()
            ruta = f"piezas/{color_letra}{nombre}.png"
            pixmap = QPixmap(ruta)
            btn.setIcon(QIcon(pixmap))
            btn.setIconSize(QSize(60, 60))
            btn.setFixedSize(70, 70)
            btn.clicked.connect(lambda checked, c=codigo: self.seleccionar(c))
            layout.addWidget(btn)

    def seleccionar(self, codigo):
        self.resultado = codigo
        self.accept()  # Cierra el diálogo y devuelve control