"""Configuracoes."""
from matriz import poligono_regular

LARGURA, ALTURA = 960, 600
FPS = 60
CHAO = 510
G = 700.0
MURALHA = (0, CHAO - 190, 150, CHAO)             # AABB da muralha
BALISTA = (100, CHAO - 206)                      # pivo da balista

# formas locais
FORMA_TRILHO = [(-14, -4), (48, -4), (48, 4), (-14, 4)]
FORMA_FLECHA = [(-16, -1.5), (10, -1.5), (16, 0), (10, 1.5), (-16, 1.5)]
FORMA_PEDRA = poligono_regular(7, 9)
FORMA_CORPO = [(-8, -34), (8, -34), (8, -12), (-8, -12)]
FORMA_CABECA = poligono_regular(10, 7)
FORMA_PERNA = [(-2.5, 0), (2.5, 0), (2.5, 12), (-2.5, 12)]
FORMA_LANCA = [(0, -1.5), (34, -1.5), (40, 0), (34, 1.5), (0, 1.5)]
FORMA_BANDEIRA = [(0, 0), (30, 4), (0, 16)]
FORMA_RAIO_SOL = [(0, -2), (22, 0), (0, 2)]
FORMA_ANEL = poligono_regular(18, 1.0)

MUNICAO = {
    "pedra":  dict(vmin=260, vmax=780, g=G, raio=9, recarga=0.7, cor=(170, 170, 180)),
    "flecha": dict(vmin=520, vmax=1150, g=420.0, raio=4, recarga=0.35, cor=(240, 220, 160)),
}

TIPOS = {
    "peao":      dict(escala=0.9, vel=55, hp=1, dano=4, pontos=10, cor=(210, 120, 90)),
    "cavaleiro": dict(escala=1.1, vel=100, hp=2, dano=6, pontos=25, cor=(120, 160, 230)),
    "gigante":   dict(escala=2.0, vel=30, hp=7, dano=14, pontos=80, cor=(150, 200, 110)),
}
