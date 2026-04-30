from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
from PyQt6.QtCore import Qt


class VisorJugadas(QTableWidget):
    def __init__(self):
        super().__init__()
        self.setColumnCount(3)
        self.setHorizontalHeaderLabels(["Nº", "Blancas", "Negras"])

        # Ajuste de anchos: columna de número estrecha, el resto estira
        self.setColumnWidth(0, 35)
        header = self.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)

        # Ajuste para ver 10 jugadas (aprox 30px por fila)
        self.verticalHeader().setDefaultSectionSize(30)
        self.setMinimumHeight(340)

        self.verticalHeader().setVisible(False)
        self.setAlternatingRowColors(True)
        self.setStyleSheet("""
            QTableWidget { 
                background-color: #f8f9fa; 
                border: 1px solid #ddd;
                font-size: 14px;
            }
        """)

    def añadir_movimiento(self, jugada, es_blanca):
        # Mapeo de iniciales a figuras Unicode
        figurines = {
            "K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘"
        }

        jugada_figurine = jugada
        # Buscamos si la jugada empieza por una de las letras de pieza
        for letra, simbolo in figurines.items():
            if jugada.startswith(letra):
                # Cambiamos solo la primera letra por el símbolo
                jugada_figurine = simbolo + jugada[1:]
                break

        if es_blanca:
            row_position = self.rowCount()
            self.insertRow(row_position)

            # Celda Número
            item_num = QTableWidgetItem(str(row_position + 1))
            item_num.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.setItem(row_position, 0, item_num)

            # Celda Blanca
            item_blanca = QTableWidgetItem(jugada_figurine)
            item_blanca.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.setItem(row_position, 1, item_blanca)
        else:
            # Celda Negra (en la fila que ya existe)
            row_position = self.rowCount() - 1
            item_negra = QTableWidgetItem(jugada_figurine)
            item_negra.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.setItem(row_position, 2, item_negra)

        self.scrollToBottom()