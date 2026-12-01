"""
PINBALL GEOMETRICO

Controles:
  ESPACO (segurar e soltar)       lanca a bola
  SETA ESQ / Z / botao esq mouse  flipper esquerdo
  SETA DIR / M / botao dir mouse  flipper direito
  P pausa | R reinicia | ESC sai
"""
import sys

import pygame

from jogo import Jogo


if __name__ == "__main__":
    Jogo().executa()
    pygame.quit()
    sys.exit()
