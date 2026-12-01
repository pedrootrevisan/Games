import math
import random

import pygame

from config import ALTURA, LARGURA
from matriz import compoe, rotacao, transforma_pontos, translacao


class Fragmento:
    """Fragmento de satelite."""

    def __init__(self, nivel):
        self.raio = random.uniform(22, 34)
        n = random.randint(7, 9)
        self.forma = [(self.raio * random.uniform(0.7, 1.1) * math.cos(math.tau * i / n),
                       self.raio * random.uniform(0.7, 1.1) * math.sin(math.tau * i / n)) for i in range(n)]
        lado = random.choice("NSLO")
        if lado == "N":
            self.x, self.y = random.uniform(0, LARGURA), -60
        elif lado == "S":
            self.x, self.y = random.uniform(0, LARGURA), ALTURA + 60
        elif lado == "L":
            self.x, self.y = LARGURA + 60, random.uniform(0, ALTURA)
        else:
            self.x, self.y = -60, random.uniform(0, ALTURA)
        alvo = (random.uniform(150, LARGURA - 150), random.uniform(120, ALTURA - 120))
        ang = math.atan2(alvo[1] - self.y, alvo[0] - self.x)
        v = random.uniform(70, 120) * (1 + 0.06 * nivel)
        self.vx, self.vy = math.cos(ang) * v, math.sin(ang) * v
        self.angulo = random.uniform(0, math.tau)
        self.giro = random.choice([-1, 1]) * random.uniform(0.8, 2.5)
        self.vivo = True

    @property
    def raio_col(self):
        return self.raio * 0.8

    def atualiza(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.angulo += self.giro * dt
        if self.x < -140 or self.x > LARGURA + 140 or self.y < -140 or self.y > ALTURA + 140:
            self.vivo = False

    def desenha(self, tela):
        m = compoe(translacao(self.x, self.y), rotacao(self.angulo))
        pts = transforma_pontos(m, self.forma)
        pygame.draw.polygon(tela, (90, 30, 30), pts)
        pygame.draw.polygon(tela, (255, 110, 80), pts, 2)
        pygame.draw.line(tela, (255, 110, 80), pts[0], pts[len(pts) // 2], 1)
