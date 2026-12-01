"""
DEFESA DO CASTELO

Controles:
  MOUSE         mira a balista
  ESPACO ou botao esquerdo (segurar e soltar)  carrega e atira (quanto mais segura, mais forca)
  1 / 2 (ou roda do mouse)  escolhe municao: 1 = pedra, 2 = flecha
  P pausa | R reinicia | ESC sai
"""
import sys

import pygame

from jogo import Jogo


if __name__ == "__main__":
    Jogo().executa()
    pygame.quit()
    sys.exit()
