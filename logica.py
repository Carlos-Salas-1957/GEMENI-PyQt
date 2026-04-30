import chess


class LogicaJuego:
    def __init__(self):
        self.board = chess.Board()

    def obtener_pieza_en(self, casilla_id):
        return self.board.piece_at(casilla_id)

    def es_promocion(self, origen, destino):
        """Detecta si un peón está a punto de coronar"""
        pieza = self.board.piece_at(origen)
        if pieza and pieza.piece_type == chess.PAWN:
            fila_destino = chess.square_rank(destino)
            if (pieza.color == chess.WHITE and fila_destino == 7) or \
                    (pieza.color == chess.BLACK and fila_destino == 0):
                return True
        return False

    def ejecutar_movimiento(self, origen, destino, promocion="q"):
        origen_nombre = chess.square_name(origen)
        destino_nombre = chess.square_name(destino)

        # Construimos el UCI (ej: e7e8q)
        uci_str = f"{origen_nombre}{destino_nombre}"
        if self.es_promocion(origen, destino):
            uci_str += promocion

        try:
            movimiento = chess.Move.from_uci(uci_str)
            if movimiento in self.board.legal_moves:
                san_move = self.board.san(movimiento)
                self.board.push(movimiento)
                return san_move
        except:
            pass
        return None

    def obtener_movimientos_legales_desde(self, casilla_id):
        return [m.to_square for m in self.board.legal_moves if m.from_square == casilla_id]