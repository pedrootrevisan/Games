import math
import random

import pygame

from config import ALTURA, FORMA_FLECHA, FORMA_PEDRA, LARGURA, MUNICAO
from matriz import compoe, rotacao, transforma_pontos, translacao


class Projetil:
    def __init__(self, tipo, x, y, angulo, velocidade):
        d = MUNICAO[tipo]
        self.tipo, self.x, self.y = tipo, x, y
        self.vx, self.vy = math.cos(angulo) * velocidade, math.sin(angulo) * velocidade
        self.g = d["g"]
        self.raio = d["raio"]
        self.angulo = angulo
        self.giro = random.choice([-1, 1]) * 6
        self.acertou = set()
        self.vivo = True

    def atualiza(self, dt):
        self.vy += self.g * dt                    # gravidade
        self.x += self.vx * dt                    # translacao
        self.y += self.vy * dt
        if self.tipo == "flecha":
            self.angulo = math.atan2(self.vy, self.vx)   # angulo
        else:
            self.angulo += self.giro * dt
        if self.x > LARGURA + 60 or self.x < -60 or self.y > ALTURA + 40:
            self.vivo = False

    def desenha(self, tela):
        m = compoe(translacao(self.x, self.y), rotacao(self.angulo))
        if self.tipo == "flecha":
            pts = transforma_pontos(m, FORMA_FLECHA)
            pygame.draw.polygon(tela, (240, 220, 160), pts)
        else:
            pts = transforma_pontos(m, FORMA_PEDRA)
            pygame.draw.polygon(tela, (110, 110, 120), pts)
            pygame.draw.polygon(tela, (200, 200, 210), pts, 2)
