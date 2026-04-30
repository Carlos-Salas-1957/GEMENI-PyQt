from PyQt6.QtWidgets import QLabel
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import pyqtSignal, Qt
from constantes import *

class Escaque(QLabel):
    clicado = pyqtSignal(int)

    def __init__(self, id_cuadro, fila, col):
        super().__init__()
        self.id_cuadro = id_cuadro
        self.setFixedSize(72, 72)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.color_base = COLOR_CLARO if (fila + col) % 2 == 0 else COLOR_OSCURO
        self.desmarcar()

    def poner_pieza(self, nombre_pieza):
        if nombre_pieza:
            ruta = f"piezas/{nombre_pieza}.png"
            pixmap = QPixmap(ruta)
            if not pixmap.isNull():
                self.setPixmap(pixmap.scaled(60, 60, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        else:
            self.clear()

    def marcar(self):
        self.setStyleSheet(f"background-color: #f5f682; border: 1px solid gold;")

    def marcar_destino(self):
        self.setStyleSheet(f"background-color: #b3e5fc; border: 1px solid #81d4fa;")

    def desmarcar(self):
        self.setStyleSheet(f"background-color: {self.color_base}; border: none;")

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicado.emit(self.id_cuadro)