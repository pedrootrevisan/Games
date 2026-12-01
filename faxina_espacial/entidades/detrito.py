import math
import random

import pygame

from config import ALTURA, LARGURA
from matriz import compoe, escala, poligono_regular, rotacao, transforma_pontos, translacao


class Detrito:
    """Sucata."""

    def __init__(self):
        self.x = random.uniform(70, LARGURA - 70)
        self.y = random.uniform(90, ALTURA - 70)
        a, v = random.uniform(0, math.tau), random.uniform(8, 30)
        self.vx, self.vy = math.cos(a) * v, math.sin(a) * v
        self.raio = random.uniform(9, 13)
        self.forma = poligono_regular(random.choice([3, 4, 5, 6]), self.raio, random.uniform(0, math.tau))
        self.angulo = random.uniform(0, math.tau)
        self.giro = random.uniform(-2.2, 2.2)
        self.fase = random.uniform(0, math.tau)
        self.t = 0.0
        self.vida = 14.0
        self.escala = 0.0
        self.vivo = True

    @property
    def raio_atual(self):
        return self.raio * self.escala

    def atualiza(self, dt):
        self.t += dt
        self.vida -= dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        if not (30 < self.x < LARGURA - 30):
            self.vx = -self.vx
        if not (60 < self.y < ALTURA - 30):
            self.vy = -self.vy
        self.angulo += self.giro * dt
        self.escala = min(1.0, self.t * 3) * min(1.0, self.vida / 2.5) * (1 + 0.12 * math.sin(self.t * 4 + self.fase))
        if self.vida <= 0:
            self.vivo = False

    def desenha(self, tela):
        m = compoe(translacao(self.x, self.y), rotacao(self.angulo), escala(max(self.escala, 0.01)))
        pts = transforma_pontos(m, self.forma)
        pygame.draw.polygon(tela, (25, 80, 60), pts)
        pygame.draw.polygon(tela, (110, 255, 170), pts, 2)
