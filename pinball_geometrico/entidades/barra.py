import pygame

from config import FORMA_BARRA
from matriz import compoe, rotacao, transforma_ponto, transforma_pontos, translacao


class Barra:
    """Barra giratoria."""

    def __init__(self, x, y):
        self.x, self.y = x, y
        self.ang = 0.0
        self.omega = 2.4

    def atualiza(self, h):
        self.ang += self.omega * h

    def matriz(self):
        return compoe(translacao(self.x, self.y), rotacao(self.ang))

    def segmento(self):
        m = self.matriz()
        a, b = transforma_ponto(m, (-30, 0)), transforma_ponto(m, (30, 0))
        return a[0], a[1], b[0], b[1]

    def desenha(self, tela):
        pts = transforma_pontos(self.matriz(), FORMA_BARRA)
        pygame.draw.polygon(tela, (60, 90, 140), pts)
        pygame.draw.polygon(tela, (140, 190, 255), pts, 2)
        pygame.draw.circle(tela, (140, 190, 255), (int(self.x), int(self.y)), 5)
