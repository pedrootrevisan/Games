import pygame

from config import FORMA_ALVO
from matriz import compoe, escala, transforma_pontos, translacao


class Alvo:
    """Alvo."""

    def __init__(self, x, y):
        self.x, self.y = x, y
        self.ativo = True
        self.esc = 1.0

    def aabb(self):
        return (self.x - 22, self.y - 7, self.x + 22, self.y + 7)

    def atualiza(self, dt):
        if not self.ativo:
            self.esc = max(0.0, self.esc - 4 * dt)

    def desenha(self, tela):
        if self.esc <= 0.02:
            return
        pts = transforma_pontos(compoe(translacao(self.x, self.y), escala(self.esc)), FORMA_ALVO)
        pygame.draw.polygon(tela, (40, 120, 90), pts)
        pygame.draw.polygon(tela, (110, 255, 190), pts, 2)
