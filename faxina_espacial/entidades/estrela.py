import random

import pygame

from config import ALTURA, LARGURA


class Estrela:
    def __init__(self):
        self.x, self.y = random.uniform(0, LARGURA), random.uniform(0, ALTURA)
        self.prof = random.choice([0.3, 0.6, 1.0])

    def atualiza(self, dt):
        self.x -= 20 * self.prof * dt
        if self.x < 0:
            self.x, self.y = LARGURA, random.uniform(0, ALTURA)

    def desenha(self, tela):
        v = int(70 + 130 * self.prof)
        pygame.draw.circle(tela, (v, v, v), (int(self.x), int(self.y)), 1)
