"""
FAXINA ESPACIAL

Controles:
  WASD / setas  move a sonda
  MOUSE         o 1o segmento do braco aponta para o cursor
  Q / E         dobra o cotovelo (ou use a roda do mouse)
  ESPACO / botao esquerdo (segurar)  fecha a garra -> recolhe a sucata tocada pelas pontas
  P pausa | R reinicia | ESC sai
"""
import sys

import pygame

from jogo import Jogo


if __name__ == "__main__":
    Jogo().executa()
    pygame.quit()
    sys.exit()
