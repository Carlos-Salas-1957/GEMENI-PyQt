import chess
from PyQt6.QtWidgets import QGridLayout, QWidget
from escaque import Escaque
from constantes import *

class TableroVista(QWidget):
    def __init__(self):
        super().__init__()
        self.layout_cuadros = QGridLayout(self)
        self.layout_cuadros.setSpacing(0)
        self.layout_cuadros.setContentsMargins(0, 0, 0, 0)
        self.escaques = {}
        self.crear_tablero()

    def crear_tablero(self):
        for fila in range(8):
            for col in range(8):
                cuadro_id = chess.square(col, 7 - fila)
                escaque = Escaque(cuadro_id, fila, col)
                self.layout_cuadros.addWidget(escaque, fila, col)
                self.escaques[cuadro_id] = escaque

    def actualizar_tablero(self, logica):
        for cuadro_id, escaque in self.escaques.items():
            escaque.desmarcar()
            pieza = logica.obtener_pieza_en(cuadro_id)
            if pieza:
                color = "w" if pieza.color == chess.WHITE else "b"
                tipo = pieza.symbol().upper()
                escaque.poner_pieza(f"{color}{tipo}")
            else:
                escaque.poner_pieza(None)