import math

import pygame

from colisao import colisao_aabb, colisao_circulo_segmento, colisao_circulos
from config import ALTURA, FPS, G, LARGURA, PAREDES, RAIO_BOLA, SUBPASSOS, VMAX
from entidades.alvo import Alvo
from entidades.barra import Barra
from entidades.bola import Bola
from entidades.brilho import Brilho
from entidades.bumper import Bumper
from entidades.flipper import Flipper
from matriz import compoe, escala, transforma_pontos, translacao


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Pinball Geometrico")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.SysFont(None, 26)
        self.fonte_grande = pygame.font.SysFont(None, 60)
        self.reinicia()

    def reinicia(self):
        self.flip_esq = Flipper(160, 630, 0.45, -0.45)
        self.flip_dir = Flipper(400, 630, math.pi - 0.45, math.pi + 0.45)
        self.bumpers = [Bumper(170, 300), Bumper(390, 300), Bumper(280, 375)]
        self.alvos = [Alvo(220, 110), Alvo(280, 110), Alvo(340, 110)]
        self.barra = Barra(280, 195)
        self.efeitos = []
        self.bola = Bola()
        self.bolas = 3
        self.pontos = 0
        self.carga = 0.0
        self.carregando = False
        self.t_bonus = 0.0
        self.pausado = False
        self.fim = False

    # lancador
    def solta_mola(self):
        b = self.bola
        if self.carregando and b is not None and b.no_lancador():
            b.vy = -(780 + 800 * self.carga)
        self.carregando = False
        self.carga = 0.0

    # fisica
    def resolve_segmento(self, b, seg, espessura=0.0, vsup=(0.0, 0.0), e=0.55):
        r = colisao_circulo_segmento(b.x, b.y, RAIO_BOLA + espessura, *seg)
        if r is None:
            return False
        nx, ny, pen, qx, qy = r
        b.x += nx * pen
        b.y += ny * pen
        rvx, rvy = b.vx - vsup[0], b.vy - vsup[1]
        vn = rvx * nx + rvy * ny
        if vn < 0:
            if abs(vn) < 40:
                e = 0.0                                  # repouso
            rvx -= (1 + e) * vn * nx
            rvy -= (1 + e) * vn * ny
            b.vx, b.vy = rvx + vsup[0], rvy + vsup[1]
        return True

    @staticmethod
    def vel_superficie(px, py, omega, qx, qy):
        """Velocidade de ponto em rotacao."""
        rx, ry = qx - px, qy - py
        return (-omega * ry, omega * rx)

    def passo_fisico(self, h):
        b = self.bola
        self.flip_esq.atualiza(h)
        self.flip_dir.atualiza(h)
        self.barra.atualiza(h)

        b.vy += G * h
        b.x += b.vx * h
        b.y += b.vy * h

        for seg in PAREDES:
            self.resolve_segmento(b, seg)

        for f in (self.flip_esq, self.flip_dir):
            seg = f.segmento()
            r = colisao_circulo_segmento(b.x, b.y, RAIO_BOLA + f.ESP, *seg)
            if r is not None:
                vsup = self.vel_superficie(f.px, f.py, f.omega, r[3], r[4])
                self.resolve_segmento(b, seg, f.ESP, vsup, 0.35)

        seg = self.barra.segmento()
        r = colisao_circulo_segmento(b.x, b.y, RAIO_BOLA + 4, *seg)
        if r is not None:
            vsup = self.vel_superficie(self.barra.x, self.barra.y, self.barra.omega, r[3], r[4])
            self.resolve_segmento(b, seg, 4, vsup, 0.8)

        for bp in self.bumpers:
            if colisao_circulos(b.x, b.y, RAIO_BOLA, bp.x, bp.y, bp.R):
                dx, dy = b.x - bp.x, b.y - bp.y
                d = math.hypot(dx, dy) or 1.0
                nx, ny = dx / d, dy / d
                b.x, b.y = bp.x + nx * (bp.R + RAIO_BOLA), bp.y + ny * (bp.R + RAIO_BOLA)
                vn = b.vx * nx + b.vy * ny
                if vn < 0:
                    b.vx -= 2 * vn * nx
                    b.vy -= 2 * vn * ny
                b.vx += nx * 380
                b.vy += ny * 380
                bp.pulso = 1.0
                self.pontos += 100
                self.efeitos.append(Brilho(bp.x, bp.y, (210, 130, 255)))

        caixa_bola = (b.x - RAIO_BOLA, b.y - RAIO_BOLA, b.x + RAIO_BOLA, b.y + RAIO_BOLA)
        for a in self.alvos:
            if a.ativo and colisao_aabb(caixa_bola, a.aabb()):
                ax0, ay0, ax1, ay1 = a.aabb()
                ox = min(caixa_bola[2], ax1) - max(caixa_bola[0], ax0)
                oy = min(caixa_bola[3], ay1) - max(caixa_bola[1], ay0)
                if ox < oy:
                    b.vx = -b.vx
                    b.x += ox if b.x > a.x else -ox
                else:
                    b.vy = -b.vy
                    b.y += oy if b.y > a.y else -oy
                a.ativo = False
                self.pontos += 250
                self.efeitos.append(Brilho(a.x, a.y, (110, 255, 190)))

        v = math.hypot(b.vx, b.vy)
        if v > VMAX:
            b.vx, b.vy = b.vx / v * VMAX, b.vy / v * VMAX

    def atualiza(self, dt):
        if self.pausado or self.fim:
            return
        teclas = pygame.key.get_pressed()
        mouse = pygame.mouse.get_pressed()
        self.flip_esq.pressionado = bool(teclas[pygame.K_LEFT] or teclas[pygame.K_z] or mouse[0])
        self.flip_dir.pressionado = bool(teclas[pygame.K_RIGHT] or teclas[pygame.K_m] or mouse[2])

        if self.carregando:
            self.carga = min(1.0, self.carga + 1.2 * dt)

        h = dt / SUBPASSOS
        for _ in range(SUBPASSOS):
            self.passo_fisico(h)

        b = self.bola
        b.rastro.append((b.x, b.y))
        if len(b.rastro) > 10:
            b.rastro.pop(0)

        for o in self.bumpers + self.alvos:
            o.atualiza(dt)
        for e in self.efeitos:
            e.atualiza(dt)
        self.efeitos = [e for e in self.efeitos if e.vivo]

        # bonus
        if all(not a.ativo for a in self.alvos):
            self.t_bonus += dt
            if self.t_bonus > 0.5:
                self.pontos += 1000
                self.efeitos.append(Brilho(280, 110, (255, 240, 120)))
                self.alvos = [Alvo(220, 110), Alvo(280, 110), Alvo(340, 110)]
                self.t_bonus = 0.0

        # bola perdida
        if b.y > ALTURA + 30:
            self.bolas -= 1
            if self.bolas <= 0:
                self.fim = True
            else:
                self.bola = Bola()
                self.carregando = False
                self.carga = 0.0

    # desenho
    def texto(self, msg, pos, fonte=None, cor=(220, 230, 240), centro=False):
        surf = (fonte or self.fonte).render(msg, True, cor)
        rect = surf.get_rect(center=pos) if centro else surf.get_rect(topleft=pos)
        self.tela.blit(surf, rect)

    def desenha(self):
        self.tela.fill((14, 12, 28))
        for seg in PAREDES:
            pygame.draw.line(self.tela, (120, 200, 255), (seg[0], seg[1]), (seg[2], seg[3]), 4)
        for a in self.alvos:
            a.desenha(self.tela)
        self.barra.desenha(self.tela)
        for bp in self.bumpers:
            bp.desenha(self.tela)
        self.flip_esq.desenha(self.tela)
        self.flip_dir.desenha(self.tela)

        # mola
        esc_mola = 1.0 - 0.6 * self.carga
        mola = transforma_pontos(compoe(translacao(540, 686), escala(1.0, esc_mola)),
                                 [(-14, 0), (14, 0), (14, 34), (-14, 34)])
        pygame.draw.polygon(self.tela, (255, 200, 90), mola, 2)
        for k in range(1, 4):
            y = 686 + 34 * esc_mola * k / 4
            pygame.draw.line(self.tela, (255, 200, 90), (526, y), (554, y), 1)

        for e in self.efeitos:
            e.desenha(self.tela)

        b = self.bola
        for i, (rx, ry) in enumerate(b.rastro):
            pygame.draw.circle(self.tela, (70, 90, 120), (int(rx), int(ry)), max(1, int(RAIO_BOLA * i / 12)))
        if not self.fim:
            pygame.draw.circle(self.tela, (235, 240, 255), (int(b.x), int(b.y)), RAIO_BOLA)
            pygame.draw.circle(self.tela, (255, 255, 255), (int(b.x - 3), int(b.y - 3)), 3)

        self.texto(f"Pontos: {self.pontos}", (60, 8))
        self.texto("Bolas:", (400, 8))
        for k in range(self.bolas):
            pygame.draw.circle(self.tela, (235, 240, 255), (470 + 22 * k, 17), 7)
        if not self.fim and b.no_lancador():
            self.texto("Segure ESPACO e solte", (300, 650), cor=(255, 200, 90), centro=True)
        self.texto("Z / M ou setas = flippers", (300, 705), cor=(110, 125, 150), centro=True)

        if self.pausado:
            self.texto("PAUSADO", (300, 360), self.fonte_grande, centro=True)
        if self.fim:
            self.texto("FIM DE JOGO", (300, 330), self.fonte_grande, (255, 120, 120), centro=True)
            self.texto(f"Pontuacao: {self.pontos}  -  R para reiniciar", (300, 380), centro=True)
        pygame.display.flip()

    def executa(self):
        while True:
            dt = min(self.relogio.tick(FPS) / 1000.0, 0.033)
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    return
                if ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_ESCAPE:
                        return
                    if ev.key == pygame.K_SPACE and not self.pausado and not self.fim:
                        self.carregando = True
                    if ev.key == pygame.K_p and not self.fim:
                        self.pausado = not self.pausado
                    if ev.key == pygame.K_r:
                        self.reinicia()
                if ev.type == pygame.KEYUP and ev.key == pygame.K_SPACE:
                    self.solta_mola()
            self.atualiza(dt)
            self.desenha()
