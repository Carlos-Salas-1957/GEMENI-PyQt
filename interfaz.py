import chess
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel
from constantes import *
from logica import LogicaJuego
from tablero import TableroVista
from visor import VisorJugadas
from promocion import DialogoPromocion


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi App de Ajedrez - Carlos")

        # Inicializar lógica
        self.logica = LogicaJuego()
        self.casilla_origen = None

        # Widget central y layout horizontal principal
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout_principal = QHBoxLayout(self.central_widget)

        # Lado izquierdo: El Tablero
        self.tablero_vista = TableroVista()
        self.layout_principal.addWidget(self.tablero_vista)

        # Lado derecho: Panel de información
        self.panel_derecho = QVBoxLayout()
        self.layout_principal.addLayout(self.panel_derecho)

        # 1. Cabecera del panel
        self.cabecera = QLabel("MOVIMIENTOS")
        self.cabecera.setFixedHeight(40)
        self.cabecera.setStyleSheet("""
            font-weight: bold; 
            background-color: #333; 
            color: white; 
            padding-left: 10px;
            border-radius: 3px;
        """)
        self.panel_derecho.addWidget(self.cabecera)

        # 2. El Visor de jugadas
        self.visor = VisorJugadas()
        self.panel_derecho.addWidget(self.visor)

        # 3. ESPACIADOR (La "magia" para empujar todo hacia arriba)
        self.panel_derecho.addStretch()

        # Conectar los clics de los escaques
        for escaque in self.tablero_vista.escaques.values():
            escaque.clicado.connect(self.gestionar_clic)

        # Dibujo inicial
        self.tablero_vista.actualizar_tablero(self.logica)

    def gestionar_clic(self, cuadro_id):
        if self.casilla_origen is None:
            # PRIMER CLIC: Selección de pieza
            pieza = self.logica.obtener_pieza_en(cuadro_id)
            if pieza and pieza.color == self.logica.board.turn:
                self.casilla_origen = cuadro_id
                self.limpiar_marcas_visuales()

                # Marcar origen (Amarillo)
                self.tablero_vista.escaques[cuadro_id].marcar()

                # Marcar destinos legales (Azul)
                destinos = self.logica.obtener_movimientos_legales_desde(cuadro_id)
                for d_id in destinos:
                    self.tablero_vista.escaques[d_id].marcar_destino()
        else:
            # SEGUNDO CLIC: Intento de movimiento
            promo = "q"
            if self.logica.es_promocion(self.casilla_origen, cuadro_id):
                dialogo = DialogoPromocion(self.logica.board.turn == chess.WHITE, self)
                if dialogo.exec():
                    promo = dialogo.resultado

            es_blanca = self.logica.board.turn == chess.WHITE
            jugada_txt = self.logica.ejecutar_movimiento(self.casilla_origen, cuadro_id, promo)

            if jugada_txt:
                self.visor.añadir_movimiento(jugada_txt, es_blanca)

            # Resetear estado y refrescar visualmente todo el tablero
            self.casilla_origen = None
            self.tablero_vista.actualizar_tablero(self.logica)

    def limpiar_marcas_visuales(self):
        for esc in self.tablero_vista.escaques.values():
            esc.desmarcar()