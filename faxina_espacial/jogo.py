import pygame

from colisao import colisao_circulo_segmento, colisao_circulos
from config import ALTURA, FPS, LARGURA
from entidades.detrito import Detrito
from entidades.estrela import Estrela
from entidades.explosao import Explosao
from entidades.fragmento import Fragmento
from entidades.sonda import Sonda


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Faxina Espacial")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.SysFont(None, 26)
        self.fonte_grande = pygame.font.SysFont(None, 64)
        self.estrelas = [Estrela() for _ in range(110)]
        self.reinicia()

    def reinicia(self):
        self.sonda = Sonda()
        self.detritos, self.fragmentos, self.explosoes = [], [], []
        self.pontos = 0
        self.nivel = 1
        self.tempo = 0.0
        self.t_detrito = 0.5
        self.t_fragmento = 2.0
        self.pausado = False
        self.fim = False

    def atualiza(self, dt):
        for e in self.estrelas:
            e.atualiza(dt)
        if self.pausado or self.fim:
            return
        self.tempo += dt
        self.nivel = 1 + self.pontos // 100
        s = self.sonda
        teclas = pygame.key.get_pressed()
        fechando = pygame.mouse.get_pressed()[0] or teclas[pygame.K_SPACE]
        s.atualiza(dt, teclas, pygame.mouse.get_pos(), fechando)

        self.t_detrito -= dt
        if self.t_detrito <= 0 and len(self.detritos) < 8:
            self.detritos.append(Detrito())
            self.t_detrito = max(0.8, 1.8 - 0.1 * self.nivel)
        self.t_fragmento -= dt
        if self.t_fragmento <= 0:
            self.fragmentos.append(Fragmento(self.nivel))
            self.t_fragmento = max(0.9, 2.6 - 0.2 * self.nivel)

        for lista in (self.detritos, self.fragmentos, self.explosoes):
            for o in lista:
                o.atualiza(dt)

        p0, p1, p2, ponta = s.pontos_chave()

        # coleta
        if s.abertura < 0.4:
            for d in self.detritos:
                if d.vivo and colisao_circulos(ponta[0], ponta[1], 11, d.x, d.y, d.raio_atual):
                    d.vivo = False
                    self.pontos += 10
                    s.energia = min(100.0, s.energia + 6)
                    self.explosoes.append(Explosao(d.x, d.y, (110, 255, 170), 0.6))

        # dano
        if s.invul <= 0:
            for f in self.fragmentos:
                r = f.raio_col
                bateu = (colisao_circulos(s.x, s.y, s.RAIO, f.x, f.y, r)
                         or colisao_circulo_segmento(f.x, f.y, r, p0[0], p0[1], p1[0], p1[1]) is not None
                         or colisao_circulo_segmento(f.x, f.y, r, p1[0], p1[1], p2[0], p2[1]) is not None
                         or colisao_circulos(ponta[0], ponta[1], 8, f.x, f.y, r))
                if bateu:
                    f.vivo = False
                    s.energia -= 20
                    s.invul = 1.2
                    self.explosoes.append(Explosao(f.x, f.y, (255, 120, 90), f.raio / 20))
                    if s.energia <= 0:
                        self.fim = True
                        self.explosoes.append(Explosao(s.x, s.y, (255, 200, 120), 3))
                    break

        self.detritos = [d for d in self.detritos if d.vivo]
        self.fragmentos = [f for f in self.fragmentos if f.vivo]
        self.explosoes = [e for e in self.explosoes if e.vivo]

    def texto(self, msg, pos, fonte=None, cor=(220, 230, 240), centro=False):
        surf = (fonte or self.fonte).render(msg, True, cor)
        rect = surf.get_rect(center=pos) if centro else surf.get_rect(topleft=pos)
        self.tela.blit(surf, rect)

    def desenha(self):
        self.tela.fill((6, 8, 20))
        for e in self.estrelas:
            e.desenha(self.tela)
        for d in self.detritos:
            d.desenha(self.tela)
        for f in self.fragmentos:
            f.desenha(self.tela)
        if not self.fim:
            self.sonda.desenha(self.tela)
        for e in self.explosoes:
            e.desenha(self.tela)

        self.texto(f"Sucata: {self.pontos}", (12, 10))
        self.texto(f"Nivel: {self.nivel}", (12, 34))
        self.texto("Energia", (LARGURA - 232, 10))
        en = max(0.0, self.sonda.energia) / 100
        cor = (110, 255, 170) if en > 0.35 else (255, 120, 90)
        pygame.draw.rect(self.tela, (50, 60, 80), (LARGURA - 160, 12, 140, 14), 1)
        pygame.draw.rect(self.tela, cor, (LARGURA - 158, 14, int(136 * en), 10))
        self.texto("WASD move | mouse mira | Q/E cotovelo | ESPACO fecha a garra | P pausa | R reinicia",
                   (12, ALTURA - 26), cor=(120, 135, 160))

        if self.pausado:
            self.texto("PAUSADO", (LARGURA // 2, ALTURA // 2), self.fonte_grande, centro=True)
        if self.fim:
            self.texto("SONDA DESTRUIDA", (LARGURA // 2, ALTURA // 2 - 30), self.fonte_grande,
                       (255, 120, 120), centro=True)
            self.texto(f"Sucata recolhida: {self.pontos}  -  R para reiniciar",
                       (LARGURA // 2, ALTURA // 2 + 25), centro=True)
        pygame.display.flip()

    def executa(self):
        while True:
            dt = min(self.relogio.tick(FPS) / 1000.0, 0.05)
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    return
                if ev.type == pygame.MOUSEWHEEL:
                    self.sonda.gira_cotovelo(ev.y * 0.2)
                if ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_ESCAPE:
                        return
                    if ev.key == pygame.K_p and not self.fim:
                        self.pausado = not self.pausado
                    if ev.key == pygame.K_r:
                        self.reinicia()
            self.atualiza(dt)
            self.desenha()
