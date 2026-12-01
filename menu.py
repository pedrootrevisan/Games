"""Menu de jogos."""
import os
import subprocess
import sys

import pygame

RAIZ = os.path.dirname(os.path.abspath(__file__))
JOGOS = [
    ("Faxina Espacial", "faxina_espacial"),
    ("Pinball Geometrico", "pinball_geometrico"),
    ("Defesa do Castelo", "defesa_castelo"),
]
LARGURA, ALTURA = 640, 400


def abre_janela():
    pygame.display.init()
    pygame.display.set_caption("Menu de Jogos")
    return pygame.display.set_mode((LARGURA, ALTURA))


def executa_jogo(pasta):
    # processo separado: cada jogo tem seus proprios modulos (config, jogo, entidades)
    subprocess.run([sys.executable, "main.py"], cwd=os.path.join(RAIZ, pasta))


def opcoes():
    return [pygame.Rect(LARGURA // 2 - 160, 130 + i * 70, 320, 50) for i in range(len(JOGOS))]


def main():
    pygame.init()
    tela = abre_janela()
    fonte_titulo = pygame.font.SysFont("arial", 40, bold=True)
    fonte = pygame.font.SysFont("arial", 24)
    relogio = pygame.time.Clock()
    sel = 0

    while True:
        escolha = None
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                return
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    return
                if ev.key in (pygame.K_UP, pygame.K_w):
                    sel = (sel - 1) % len(JOGOS)
                if ev.key in (pygame.K_DOWN, pygame.K_s):
                    sel = (sel + 1) % len(JOGOS)
                if ev.key in (pygame.K_RETURN, pygame.K_SPACE):
                    escolha = sel
                if pygame.K_1 <= ev.key < pygame.K_1 + len(JOGOS):
                    escolha = ev.key - pygame.K_1
            if ev.type == pygame.MOUSEMOTION:
                for i, r in enumerate(opcoes()):
                    if r.collidepoint(ev.pos):
                        sel = i
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                for i, r in enumerate(opcoes()):
                    if r.collidepoint(ev.pos):
                        escolha = i

        if escolha is not None:
            pygame.display.quit()  # esconde o menu enquanto o jogo roda
            executa_jogo(JOGOS[escolha][1])
            tela = abre_janela()
            continue

        # desenho
        tela.fill((15, 18, 35))
        titulo = fonte_titulo.render("Escolha um jogo", True, (240, 240, 255))
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 70)))
        for i, ((nome, _), r) in enumerate(zip(JOGOS, opcoes())):
            ativo = i == sel
            pygame.draw.rect(tela, (70, 90, 170) if ativo else (35, 40, 70), r, border_radius=8)
            texto = fonte.render(f"{i + 1}. {nome}", True, (255, 255, 255))
            tela.blit(texto, texto.get_rect(center=r.center))
        dica = fonte.render("setas/mouse + ENTER  |  ESC sai", True, (130, 130, 160))
        tela.blit(dica, dica.get_rect(center=(LARGURA // 2, ALTURA - 30)))
        pygame.display.flip()
        relogio.tick(60)


if __name__ == "__main__":
    main()
    pygame.quit()
