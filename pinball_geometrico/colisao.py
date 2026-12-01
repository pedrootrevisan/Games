"""Colisoes."""
import math


def colisao_circulos(x1, y1, r1, x2, y2, r2):
    dx, dy = x1 - x2, y1 - y2
    return dx * dx + dy * dy <= (r1 + r2) ** 2


def aabb_de_pontos(pontos):
    xs = [p[0] for p in pontos]
    ys = [p[1] for p in pontos]
    return min(xs), min(ys), max(xs), max(ys)


def colisao_aabb(a, b):
    """AABB x AABB."""
    return a[0] <= b[2] and a[2] >= b[0] and a[1] <= b[3] and a[3] >= b[1]


def ponto_mais_proximo_segmento(px, py, ax, ay, bx, by):
    abx, aby = bx - ax, by - ay
    comp2 = abx * abx + aby * aby
    t = 0.0 if comp2 == 0 else ((px - ax) * abx + (py - ay) * aby) / comp2
    t = max(0.0, min(1.0, t))
    return ax + t * abx, ay + t * aby


def colisao_circulo_segmento(cx, cy, r, ax, ay, bx, by):
    """Circulo x segmento."""
    qx, qy = ponto_mais_proximo_segmento(cx, cy, ax, ay, bx, by)
    dx, dy = cx - qx, cy - qy
    d2 = dx * dx + dy * dy
    if d2 > r * r:
        return None
    d = math.sqrt(d2)
    if d == 0:  # centro sobre o segmento
        abx, aby = bx - ax, by - ay
        n = math.hypot(abx, aby) or 1.0
        return -aby / n, abx / n, r, qx, qy
    return dx / d, dy / d, r - d, qx, qy
