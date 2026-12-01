import math
import random

import pygame

from config import CHAO, FORMA_CABECA, FORMA_CORPO, FORMA_LANCA, FORMA_PERNA, LARGURA, TIPOS
from matriz import compoe, escala, rotacao, transforma_pontos, translacao


class Inimigo:
    def __init__(self, tipo, onda):
        d = TIPOS[tipo]
        self.tipo = tipo
        self.esc = d["escala"]
        self.vel = d["vel"] * (1 + 0.03 * onda)
        self.hp, self.hp_max = d["hp"], d["hp"]
        self.dano, self.pontos, self.cor = d["dano"], d["pontos"], d["cor"]
        self.raio = 17 * self.esc
        self.x = LARGURA + 30 + random.uniform(0, 60)
        self.fase = random.uniform(0, math.tau)
        self.atacando = False
        self.t_ataque = 0.6
        self.flash = 0.0
        self.vivo = True

    @property
    def cy(self):
        return CHAO - 22 * self.esc               # centro

    def aabb(self):
        return (self.x - self.raio, CHAO - 2 * self.raio, self.x + self.raio, CHAO)

    def atualiza(self, dt):
        self.flash = max(0.0, self.flash - dt)
        if self.atacando:
            self.fase += dt * 9
        else:
            self.fase += dt * (self.vel / 55) * 7
            self.x -= self.vel * dt

    def desenha(self, tela):
        s = self.esc
        bob = -abs(math.sin(self.fase)) * 2 if not self.atacando else 0
        # espelho
        m = compoe(translacao(self.x, CHAO + bob * s), escala(-s, s))
        cor = (255, 255, 255) if self.flash > 0 else self.cor
        escuro = tuple(c // 2 for c in cor)
        quadril = compoe(m, translacao(0, -12))
        for sinal in (-1, 1):                      # pernas
            pts = transforma_pontos(compoe(quadril, rotacao(sinal * 0.7 * math.sin(self.fase))), FORMA_PERNA)
            pygame.draw.polygon(tela, escuro, pts)
        ang_lanca = (-0.3 + 0.25 * math.sin(self.fase)) if not self.atacando else (0.2 + 0.9 * math.sin(self.fase))
        pts = transforma_pontos(compoe(m, translacao(4, -26), rotacao(ang_lanca)), FORMA_LANCA)
        pygame.draw.polygon(tela, (200, 200, 210), pts)
        pts = transforma_pontos(m, FORMA_CORPO)
        pygame.draw.polygon(tela, escuro, pts)
        pygame.draw.polygon(tela, cor, pts, 2)
        pts = transforma_pontos(compoe(m, translacao(0, -41)), FORMA_CABECA)
        pygame.draw.polygon(tela, cor, pts)
        if self.hp_max > 1:                        # barra de vida
            w = 34 * self.esc
            y = CHAO - 52 * self.esc
            pygame.draw.rect(tela, (60, 30, 30), (self.x - w / 2, y, w, 4))
            pygame.draw.rect(tela, (110, 255, 130), (self.x - w / 2, y, w * max(0, self.hp) / self.hp_max, 4))
