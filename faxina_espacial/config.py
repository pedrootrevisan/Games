"""Configuracoes."""
import math

from matriz import poligono_regular

LARGURA, ALTURA = 960, 640
FPS = 60
L1, L2, L3 = 110, 90, 30          # braco 1, braco 2, dedos

FORMA_CORPO = poligono_regular(8, 26, math.pi / 8)
FORMA_PAINEL = [(-38, -8), (38, -8), (38, 8), (-38, 8)]
FORMA_BRACO1 = [(-8, -8), (L1, -5), (L1, 5), (-8, 8)]
FORMA_BRACO2 = [(-6, -5), (L2, -4), (L2, 4), (-6, 5)]
FORMA_DEDO = [(0, -3), (L3, -2), (L3 + 6, 0), (L3, 2), (0, 3)]
FORMA_ANEL = poligono_regular(18, 1.0)


def tecla(teclas, *ks):
    return any(teclas[k] for k in ks)


def normaliza(a):
    return (a + math.pi) % math.tau - math.pi
