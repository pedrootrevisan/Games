import pygame

from config import FORMA_BUMPER
from matriz import compoe, escala, rotacao, transforma_pontos, translacao


class Bumper:
    R = 28

    def __init__(self, x, y):
        self.x, self.y = x, y
        self.pulso = 0.0

    def atualiza(self, dt):
        self.pulso = max(0.0, self.pulso - 4 * dt)

    def desenha(self, tela):
        esc = 1 + 0.35 * self.pulso                          # escala
        pts = transforma_pontos(compoe(translacao(self.x, self.y), rotacao(self.pulso * 1.5), escala(esc)),
                                FORMA_BUMPER)
        pygame.draw.polygon(tela, (80, 40, 110), pts)
        pygame.draw.polygon(tela, (210, 130, 255) if self.pulso > 0.1 else (150, 90, 200), pts, 3)
        pygame.draw.circle(tela, (210, 130, 255), (int(self.x), int(self.y)), 6)
