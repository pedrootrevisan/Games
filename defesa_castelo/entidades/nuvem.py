import random

import pygame

from config import LARGURA


class Nuvem:
    def __init__(self):
        self.x = random.uniform(0, LARGURA)
        self.y = random.uniform(30, 190)
        self.esc = random.uniform(0.7, 1.4)
        self.vel = random.uniform(6, 18)

    def atualiza(self, dt):
        self.x -= self.vel * dt
        if self.x < -120:
            self.x = LARGURA + 120
            self.y = random.uniform(30, 190)

    def desenha(self, tela):
        for dx, dy, r in ((0, 0, 24), (26, -8, 30), (54, 0, 24), (26, 8, 22)):
            pygame.draw.circle(tela, (235, 240, 250),
                               (int(self.x + dx * self.esc), int(self.y + dy * self.esc)), int(r * self.esc))
