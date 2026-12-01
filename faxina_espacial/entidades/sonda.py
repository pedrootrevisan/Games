import math

import pygame

from config import ALTURA, FORMA_BRACO1, FORMA_BRACO2, FORMA_CORPO, FORMA_DEDO, FORMA_PAINEL, L1, L2, L3, LARGURA, normaliza, tecla
from matriz import compoe, origem, rotacao, transforma_ponto, transforma_pontos, translacao


class Sonda:
    RAIO = 26

    def __init__(self):
        self.x, self.y = LARGURA / 2, ALTURA / 2
        self.vx = self.vy = 0.0
        self.ang1 = 0.0           # ombro
        self.ang2 = 0.6           # cotovelo
        self.abertura = 1.0       # garra
        self.energia = 100.0
        self.invul = 0.0
        self.t = 0.0

    def gira_cotovelo(self, delta):
        self.ang2 = max(-2.5, min(2.5, self.ang2 + delta))

    def atualiza(self, dt, teclas, mouse, fechando):
        self.t += dt
        ax = int(tecla(teclas, pygame.K_d, pygame.K_RIGHT)) - int(tecla(teclas, pygame.K_a, pygame.K_LEFT))
        ay = int(tecla(teclas, pygame.K_s, pygame.K_DOWN)) - int(tecla(teclas, pygame.K_w, pygame.K_UP))
        self.vx += ax * 360 * dt
        self.vy += ay * 360 * dt
        amortece = max(0.0, 1 - 2.2 * dt)
        self.vx *= amortece
        self.vy *= amortece
        self.x += self.vx * dt
        self.y += self.vy * dt
        if not (40 <= self.x <= LARGURA - 40):
            self.x = max(40, min(LARGURA - 40, self.x))
            self.vx = 0
        if not (40 <= self.y <= ALTURA - 40):
            self.y = max(40, min(ALTURA - 40, self.y))
            self.vy = 0

        # ombro
        alvo = math.atan2(mouse[1] - self.y, mouse[0] - self.x)
        dif = normaliza(alvo - self.ang1)
        passo = 7 * dt
        self.ang1 = normaliza(self.ang1 + max(-passo, min(passo, dif)))

        self.gira_cotovelo((int(tecla(teclas, pygame.K_e)) - int(tecla(teclas, pygame.K_q))) * 2.6 * dt)

        if fechando:
            self.abertura = max(0.0, self.abertura - 5 * dt)
        else:
            self.abertura = min(1.0, self.abertura + 3 * dt)
        self.invul = max(0.0, self.invul - dt)

    # matrizes hierarquicas
    def matrizes(self):
        m0 = compoe(translacao(self.x, self.y), rotacao(self.ang1))           # ombro
        m1 = compoe(m0, translacao(L1, 0), rotacao(self.ang2))               # cotovelo
        m2 = compoe(m1, translacao(L2, 0))                                   # punho
        return m0, m1, m2

    def pontos_chave(self):
        m0, m1, m2 = self.matrizes()
        return origem(m0), origem(m1), origem(m2), transforma_ponto(m2, (L3 + 4, 0))

    def desenha(self, tela):
        if self.invul > 0 and int(self.invul * 12) % 2 == 0:
            return
        m0, m1, m2 = self.matrizes()
        # paineis
        inclina = 0.25 * math.sin(self.t * 1.2)
        for sinal in (-1, 1):
            m = compoe(translacao(self.x, self.y), rotacao(inclina), translacao(0, sinal * 44))
            pts = transforma_pontos(m, FORMA_PAINEL)
            pygame.draw.polygon(tela, (30, 60, 110), pts)
            pygame.draw.polygon(tela, (110, 170, 240), pts, 2)
        corpo = transforma_pontos(translacao(self.x, self.y), FORMA_CORPO)
        pygame.draw.polygon(tela, (60, 70, 95), corpo)
        pygame.draw.polygon(tela, (190, 210, 240), corpo, 2)
        r_luz = 4 + 2 * math.sin(self.t * 6)
        pygame.draw.circle(tela, (255, 90, 90), (int(self.x), int(self.y)), int(r_luz))

        # braco
        b1 = transforma_pontos(m0, FORMA_BRACO1)
        b2 = transforma_pontos(m1, FORMA_BRACO2)
        pygame.draw.polygon(tela, (150, 160, 180), b1)
        pygame.draw.polygon(tela, (230, 235, 245), b1, 2)
        pygame.draw.polygon(tela, (130, 140, 165), b2)
        pygame.draw.polygon(tela, (230, 235, 245), b2, 2)
        _, p1, p2, _ = self.pontos_chave()
        pygame.draw.circle(tela, (255, 210, 90), (int(p1[0]), int(p1[1])), 7)
        pygame.draw.circle(tela, (255, 210, 90), (int(p2[0]), int(p2[1])), 6)

        # garra
        f = 0.10 + 0.55 * self.abertura
        for sinal in (-1, 1):
            m = compoe(m2, translacao(0, sinal * 5), rotacao(sinal * f))
            pts = transforma_pontos(m, FORMA_DEDO)
            pygame.draw.polygon(tela, (255, 210, 90), pts)
            pygame.draw.polygon(tela, (255, 245, 200), pts, 1)
