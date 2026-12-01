import pygame

from config import FORMA_ANEL
from matriz import compoe, escala, rotacao, transforma_pontos, translacao


class Brilho:
    def __init__(self, x, y, cor):
        self.x, self.y, self.cor = x, y, cor
        self.t, self.dur, self.vivo = 0.0, 0.35, True

    def atualiza(self, dt):
        self.t += dt
        if self.t >= self.dur:
            self.vivo = False

    def desenha(self, tela):
        p = self.t / self.dur
        pts = transforma_pontos(compoe(translacao(self.x, self.y), rotacao(p * 2), escala(10 + 36 * p)), FORMA_ANEL)
        pygame.draw.polygon(tela, tuple(int(c * (1 - p)) for c in self.cor), pts, 2)
