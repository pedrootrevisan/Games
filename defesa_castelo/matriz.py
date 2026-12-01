"""Matrizes 3x3."""
import math


def identidade():
    return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def multiplica(a, b):
    """a * b"""
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def translacao(tx, ty):
    return [[1, 0, tx], [0, 1, ty], [0, 0, 1]]


def rotacao(theta):
    c, s = math.cos(theta), math.sin(theta)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def escala(sx, sy=None):
    if sy is None:
        sy = sx
    return [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]


def compoe(*matrizes):
    """T * R * S"""
    m = identidade()
    for x in matrizes:
        m = multiplica(m, x)
    return m


def transforma_ponto(m, p):
    x, y = p
    return (m[0][0] * x + m[0][1] * y + m[0][2],
            m[1][0] * x + m[1][1] * y + m[1][2])


def transforma_pontos(m, pontos):
    return [transforma_ponto(m, p) for p in pontos]


def origem(m):
    """Origem no mundo."""
    return (m[0][2], m[1][2])


def poligono_regular(n, raio, fase=0.0):
    return [(raio * math.cos(fase + 2 * math.pi * i / n),
             raio * math.sin(fase + 2 * math.pi * i / n)) for i in range(n)]
