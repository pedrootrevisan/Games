import math
import random

import pygame

from colisao import colisao_aabb, colisao_circulos
from config import ALTURA, BALISTA, CHAO, FORMA_BANDEIRA, FORMA_FLECHA, FORMA_PEDRA, FORMA_RAIO_SOL, FORMA_TRILHO, FPS, LARGURA, MUNICAO, MURALHA
from entidades.explosao import Explosao
from entidades.inimigo import Inimigo
from entidades.nuvem import Nuvem
from entidades.projetil import Projetil
from matriz import compoe, escala, rotacao, transforma_ponto, transforma_pontos, translacao


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Defesa do Castelo")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.SysFont(None, 26)
        self.fonte_grande = pygame.font.SysFont(None, 64)
        self.nuvens = [Nuvem() for _ in range(5)]
        self.t_global = 0.0
        self.reinicia()

    def reinicia(self):
        self.projeteis, self.inimigos, self.explosoes = [], [], []
        self.hp = 100.0
        self.pontos = 0
        self.onda = 0
        self.a_spawnar = 0
        self.t_spawn = 0.0
        self.pausa_onda = 2.0
        self.banner = 0.0
        self.municao = "pedra"
        self.carga = 0.0
        self.carregando = False
        self.recarga = 0.0
        self.angulo = -0.6
        self.tremor = 0.0
        self.pausado = False
        self.fim = False

    # balista
    def boca(self):
        return (BALISTA[0] + math.cos(self.angulo) * 46, BALISTA[1] + math.sin(self.angulo) * 46)

    def velocidade(self, carga):
        d = MUNICAO[self.municao]
        return d["vmin"] + (d["vmax"] - d["vmin"]) * carga

    def atira(self):
        if self.carga < 0.05:
            return
        bx, by = self.boca()
        self.projeteis.append(Projetil(self.municao, bx, by, self.angulo, self.velocidade(self.carga)))
        self.recarga = MUNICAO[self.municao]["recarga"]
        self.carga = 0.0

    # ondas
    def inicia_onda(self):
        self.onda += 1
        self.a_spawnar = 4 + 2 * self.onda
        self.t_spawn = 0.5
        self.banner = 2.0

    def spawn(self):
        r = random.random()
        if self.onda >= 4 and r < 0.12:
            tipo = "gigante"
        elif self.onda >= 2 and r < 0.40:
            tipo = "cavaleiro"
        else:
            tipo = "peao"
        self.inimigos.append(Inimigo(tipo, self.onda))

    # logica
    def atualiza(self, dt):
        self.t_global += dt
        for n in self.nuvens:
            n.atualiza(dt)
        if self.pausado or self.fim:
            return

        mx, my = pygame.mouse.get_pos()
        self.angulo = max(-1.45, min(0.25, math.atan2(my - BALISTA[1], mx - BALISTA[0])))
        teclas = pygame.key.get_pressed()
        quer = bool(pygame.mouse.get_pressed()[0] or teclas[pygame.K_SPACE])
        self.recarga = max(0.0, self.recarga - dt)
        if quer and self.recarga <= 0:
            self.carregando = True
            self.carga = min(1.0, self.carga + dt / 1.0)
        elif self.carregando and not quer:
            self.atira()
            self.carregando = False
        elif not quer:
            self.carregando = False
            self.carga = 0.0

        # ondas
        if self.a_spawnar > 0:
            self.t_spawn -= dt
            if self.t_spawn <= 0:
                self.spawn()
                self.a_spawnar -= 1
                self.t_spawn = max(0.5, 1.8 - 0.08 * self.onda)
        elif not self.inimigos:
            self.pausa_onda -= dt
            if self.pausa_onda <= 0:
                self.pausa_onda = 4.0
                self.inicia_onda()
        self.banner = max(0.0, self.banner - dt)
        self.tremor = max(0.0, self.tremor - dt)

        for lista in (self.projeteis, self.inimigos, self.explosoes):
            for o in lista:
                o.atualiza(dt)

        # inimigo x muralha
        for i in self.inimigos:
            if colisao_aabb(i.aabb(), MURALHA):
                i.atacando = True
                i.x = max(i.x, MURALHA[2] + i.raio - 2)
                i.t_ataque -= dt
                if i.t_ataque <= 0:
                    i.t_ataque = 1.0
                    self.hp -= i.dano
                    self.tremor = 0.25
                    self.explosoes.append(Explosao(MURALHA[2], CHAO - 60, (255, 180, 90), 0.4, 0.25))
        if self.hp <= 0:
            self.hp = 0
            self.fim = True

        # projetil x inimigo
        for p in self.projeteis:
            if not p.vivo:
                continue
            if p.y >= CHAO - 3:
                p.vivo = False
                if p.tipo == "pedra":
                    self.explode_pedra(p.x, CHAO, None)
                continue
            for i in self.inimigos:
                if not i.vivo or i in p.acertou:
                    continue
                if colisao_circulos(p.x, p.y, p.raio, i.x, i.cy, i.raio):
                    if p.tipo == "pedra":
                        p.vivo = False
                        self.explode_pedra(p.x, p.y, i)
                        break
                    p.acertou.add(i)               # flecha perfura
                    self.dano_inimigo(i, 2)
                    self.explosoes.append(Explosao(p.x, p.y, (255, 240, 160), 0.3, 0.25))

        self.projeteis = [p for p in self.projeteis if p.vivo]
        self.inimigos = [i for i in self.inimigos if i.vivo]
        self.explosoes = [e for e in self.explosoes if e.vivo]

    def dano_inimigo(self, i, dano):
        i.hp -= dano
        i.flash = 0.08
        if i.hp <= 0 and i.vivo:
            i.vivo = False
            self.pontos += i.pontos
            self.explosoes.append(Explosao(i.x, i.cy, i.cor, i.esc * 0.6))

    def explode_pedra(self, x, y, alvo_direto):
        self.explosoes.append(Explosao(x, y, (255, 200, 110), 1.1, 0.45))
        for i in self.inimigos:
            if i.vivo and colisao_circulos(x, y, 55, i.x, i.cy, i.raio):   # area
                self.dano_inimigo(i, 2 + (1 if i is alvo_direto else 0))

    # desenho
    def texto(self, msg, pos, fonte=None, cor=(30, 35, 50), centro=False):
        surf = (fonte or self.fonte).render(msg, True, cor)
        rect = surf.get_rect(center=pos) if centro else surf.get_rect(topleft=pos)
        self.tela.blit(surf, rect)

    def desenha_cenario(self):
        self.tela.fill((120, 175, 235))
        for k in range(6):                                              # faixas do ceu
            pygame.draw.rect(self.tela, (120 + k * 12, 175 + k * 8, 235 - k * 3), (0, k * 70, LARGURA, 72))
        # sol
        sx, sy = 820, 90
        for k in range(12):
            m = compoe(translacao(sx, sy), rotacao(self.t_global * 0.4 + k * math.tau / 12), translacao(40, 0))
            pygame.draw.polygon(self.tela, (255, 220, 110), transforma_pontos(m, FORMA_RAIO_SOL))
        pygame.draw.circle(self.tela, (255, 235, 140), (sx, sy), 34)
        for n in self.nuvens:
            n.desenha(self.tela)
        # colinas
        pygame.draw.polygon(self.tela, (90, 140, 110), [(0, CHAO), (200, 380), (420, 440), (640, 360), (860, 430), (960, CHAO)])
        pygame.draw.rect(self.tela, (80, 150, 80), (0, CHAO, LARGURA, ALTURA - CHAO))
        pygame.draw.line(self.tela, (50, 110, 50), (0, CHAO), (LARGURA, CHAO), 3)

    def desenha_castelo(self):
        ox = random.uniform(-3, 3) if self.tremor > 0 else 0
        oy = random.uniform(-3, 3) if self.tremor > 0 else 0
        base = translacao(ox, oy)
        x0, y0, x1, y1 = MURALHA
        parede = transforma_pontos(base, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
        pygame.draw.polygon(self.tela, (130, 130, 145), parede)
        pygame.draw.polygon(self.tela, (70, 70, 85), parede, 3)
        for k in range(4):                                              # ameias
            ax = x0 + 8 + k * 36
            pts = transforma_pontos(base, [(ax, y0 - 16), (ax + 22, y0 - 16), (ax + 22, y0), (ax, y0)])
            pygame.draw.polygon(self.tela, (130, 130, 145), pts)
            pygame.draw.polygon(self.tela, (70, 70, 85), pts, 2)
        porta = transforma_pontos(base, [(110, y1), (110, y1 - 46), (122, y1 - 58), (134, y1 - 46), (134, y1)])
        pygame.draw.polygon(self.tela, (70, 45, 30), porta)
        # bandeira
        ondula = 0.25 * math.sin(self.t_global * 5)
        m = compoe(base, translacao(x0 + 14, y0 - 62), rotacao(ondula), escala(1.0 + 0.1 * math.sin(self.t_global * 7), 1.0))
        pygame.draw.line(self.tela, (60, 60, 70), (x0 + 14 + ox, y0 - 16 + oy), (x0 + 14 + ox, y0 - 64 + oy), 3)
        pygame.draw.polygon(self.tela, (220, 60, 60), transforma_pontos(m, FORMA_BANDEIRA))

    def desenha_balista(self):
        bx, by = BALISTA
        pygame.draw.polygon(self.tela, (90, 60, 40), [(bx - 22, by + 16), (bx + 22, by + 16), (bx + 10, by), (bx - 10, by)])
        m = compoe(translacao(bx, by), rotacao(self.angulo))
        pygame.draw.polygon(self.tela, (120, 80, 50), transforma_pontos(m, FORMA_TRILHO))
        pontas = [transforma_ponto(m, p) for p in ((34, -26), (26, -9), (26, 9), (34, 26))]
        pygame.draw.lines(self.tela, (90, 60, 40), False, pontas, 5)
        puxa = 26 * self.carga                                          # corda
        noque = transforma_ponto(m, (34 - puxa, 0))
        pygame.draw.line(self.tela, (240, 235, 220), pontas[0], noque, 2)
        pygame.draw.line(self.tela, (240, 235, 220), pontas[3], noque, 2)
        if self.recarga <= 0:                                           # projetil no trilho
            mp = compoe(m, translacao(30 - puxa, 0))
            if self.municao == "flecha":
                pygame.draw.polygon(self.tela, (240, 220, 160), transforma_pontos(mp, FORMA_FLECHA))
            else:
                pygame.draw.polygon(self.tela, (110, 110, 120), transforma_pontos(compoe(mp, translacao(4, 0)), FORMA_PEDRA))
        if self.carregando:                                             # trajetoria
            d = MUNICAO[self.municao]
            v = self.velocidade(self.carga)
            x, y = self.boca()
            vx, vy = math.cos(self.angulo) * v, math.sin(self.angulo) * v
            for k in range(30):
                for _ in range(3):
                    vy += d["g"] * 0.015
                    x += vx * 0.015
                    y += vy * 0.015
                if y >= CHAO or x > LARGURA:
                    break
                pygame.draw.circle(self.tela, (255, 255, 255), (int(x), int(y)), 2)

    def desenha(self):
        self.desenha_cenario()
        self.desenha_castelo()
        for i in self.inimigos:
            i.desenha(self.tela)
        self.desenha_balista()
        for p in self.projeteis:
            p.desenha(self.tela)
        for e in self.explosoes:
            e.desenha(self.tela)

        # HUD
        self.texto(f"Onda {self.onda}", (12, 10))
        self.texto(f"Pontos: {self.pontos}", (12, 34))
        self.texto(f"Municao: {self.municao.upper()}  (1 / 2)", (12, 58))
        self.texto("Castelo", (LARGURA - 232, 10))
        pygame.draw.rect(self.tela, (40, 40, 55), (LARGURA - 160, 12, 140, 14), 1)
        pygame.draw.rect(self.tela, (110, 220, 120) if self.hp > 35 else (230, 90, 80),
                         (LARGURA - 158, 14, int(136 * self.hp / 100), 10))
        pygame.draw.rect(self.tela, (40, 40, 55), (12, ALTURA - 24, 160, 12), 1)
        pygame.draw.rect(self.tela, (255, 200, 80), (14, ALTURA - 22, int(156 * self.carga), 8))
        self.texto("segure ESPACO / clique e solte para atirar", (186, ALTURA - 26), cor=(235, 245, 235))

        if self.banner > 0 and not self.fim:
            self.texto(f"ONDA {self.onda}", (LARGURA // 2, 120), self.fonte_grande, (255, 255, 255), centro=True)
        if self.pausado:
            self.texto("PAUSADO", (LARGURA // 2, ALTURA // 2), self.fonte_grande, (255, 255, 255), centro=True)
        if self.fim:
            self.texto("O CASTELO CAIU", (LARGURA // 2, ALTURA // 2 - 30), self.fonte_grande, (255, 90, 90), centro=True)
            self.texto(f"Onda {self.onda}  -  {self.pontos} pontos  -  R para reiniciar",
                       (LARGURA // 2, ALTURA // 2 + 25), cor=(255, 255, 255), centro=True)
        pygame.display.flip()

    def executa(self):
        while True:
            dt = min(self.relogio.tick(FPS) / 1000.0, 0.05)
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    return
                if ev.type == pygame.MOUSEWHEEL:
                    self.municao = "flecha" if self.municao == "pedra" else "pedra"
                if ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_ESCAPE:
                        return
                    if ev.key == pygame.K_1:
                        self.municao = "pedra"
                    if ev.key == pygame.K_2:
                        self.municao = "flecha"
                    if ev.key == pygame.K_p and not self.fim:
                        self.pausado = not self.pausado
                    if ev.key == pygame.K_r:
                        self.reinicia()
            self.atualiza(dt)
            self.desenha()
