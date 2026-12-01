import math

import pygame

from config import FORMA_ANEL
from matriz import compoe, escala, rotacao, transforma_pontos, translacao


class Explosao:
    def __init__(self, x, y, cor, tamanho=1.0):
        self.x, self.y, self.cor, self.tam = x, y, cor, tamanho
        self.t, self.dur, self.vivo = 0.0, 0.45, True

    def atualiza(self, dt):
        self.t += dt
        if self.t >= self.dur:
            self.vivo = False

    def desenha(self, tela):
        p = self.t / self.dur
        raio = (8 + 40 * p) * self.tam                       # escala
        pts = transforma_pontos(compoe(translacao(self.x, self.y), rotacao(p * 2), escala(raio)), FORMA_ANEL)
        cor = tuple(int(c * (1 - p)) for c in self.cor)
        pygame.draw.polygon(tela, cor, pts, 2)
        for i in range(8):
            a = i * math.tau / 8 + p
            pygame.draw.line(tela, cor,
                             (self.x + math.cos(a) * raio * 0.5, self.y + math.sin(a) * raio * 0.5),
                             (self.x + math.cos(a) * raio * 1.1, self.y + math.sin(a) * raio * 1.1), 2)
