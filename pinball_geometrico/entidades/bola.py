from config import RAIO_BOLA


class Bola:
    def __init__(self):
        self.x, self.y = 540.0, 680 - RAIO_BOLA
        self.vx = self.vy = 0.0
        self.rastro = []

    def no_lancador(self):
        return self.x > 520 and self.y > 560 and abs(self.vy) < 60
