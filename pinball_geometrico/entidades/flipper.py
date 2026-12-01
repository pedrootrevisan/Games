import pygame

from config import ANG_VEL_FLIPPER, FORMA_FLIPPER
from matriz import compoe, origem, rotacao, transforma_ponto, transforma_pontos, translacao


class Flipper:
    COMP, ESP = 85, 7

    def __init__(self, px, py, repouso, ativo):
        self.px, self.py = px, py
        self.repouso, self.ativo = repouso, ativo
        self.ang = repouso
        self.omega = 0.0
        self.pressionado = False

    def atualiza(self, h):
        alvo = self.ativo if self.pressionado else self.repouso
        passo = ANG_VEL_FLIPPER * h
        antigo = self.ang
        dif = alvo - self.ang
        if abs(dif) <= passo:
            self.ang = alvo
        else:
            self.ang += passo if dif > 0 else -passo
        self.omega = (self.ang - antigo) / h

    def matriz(self):
        return compoe(translacao(self.px, self.py), rotacao(self.ang))

    def segmento(self):
        m = self.matriz()
        p0, p1 = origem(m), transforma_ponto(m, (self.COMP, 0))
        return p0[0], p0[1], p1[0], p1[1]

    def desenha(self, tela):
        pts = transforma_pontos(self.matriz(), FORMA_FLIPPER)
        pygame.draw.polygon(tela, (255, 190, 70) if self.pressionado else (230, 120, 60), pts)
        pygame.draw.polygon(tela, (255, 240, 200), pts, 2)
        pygame.draw.circle(tela, (255, 240, 200), (int(self.px), int(self.py)), 4)
