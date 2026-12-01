"""Configuracoes."""
import math

from matriz import poligono_regular

LARGURA, ALTURA = 600, 720
FPS = 60
G = 980.0
RAIO_BOLA = 9
VMAX = 1700.0
SUBPASSOS = 6
ANG_VEL_FLIPPER = 20.0            # rad/s

FORMA_FLIPPER = [(0, -9), (85, -5), (85, 5), (0, 9)]
FORMA_BUMPER = poligono_regular(14, 28)
FORMA_BARRA = [(-30, -4), (30, -4), (30, 4), (-30, 4)]
FORMA_ALVO = [(-22, -7), (22, -7), (22, 7), (-22, 7)]
FORMA_ANEL = poligono_regular(16, 1.0)


def monta_paredes():
    segs = []
    cx, cy, r, n = 300, 260, 260, 28           # arco superior
    for i in range(n):
        a0 = math.pi + math.pi * i / n
        a1 = math.pi + math.pi * (i + 1) / n
        segs.append((cx + r * math.cos(a0), cy + r * math.sin(a0),
                     cx + r * math.cos(a1), cy + r * math.sin(a1)))
    segs += [
        (40, 260, 40, 560), (40, 560, 160, 630),         # lado esquerdo
        (560, 260, 560, 680), (520, 680, 560, 680),      # lado direito
        (520, 300, 520, 680),                            # lancador
        (520, 560, 400, 630),                            # guia direita
    ]
    return segs


PAREDES = monta_paredes()
