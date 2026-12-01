# Defesa do Castelo

Uma balista no alto de um castelo gira para o mouse e dispara pedras e flechas em trajetória parabólica contra ondas de invasores. Inimigos animados por matrizes (pernas, lança, escala), colisão círculo-círculo e AABB contra a muralha.

## Como rodar

Requisito: Python 3.8+.

```
pip install -r requirements.txt
python main.py
```

Os controles estão descritos no topo de `main.py`.

## Estrutura

- `main.py`: ponto de entrada
- `jogo.py`: classe `Jogo` (game loop com delta time, eventos, desenho da cena)
- `config.py`: constantes, formas locais e funções auxiliares
- `entidades/`: uma classe por arquivo (explosao.py, inimigo.py, nuvem.py, projetil.py)
- `matriz.py`: matrizes 3x3 de translação, rotação e escala feitas à mão
- `colisao.py`: colisões feitas à mão (círculo, AABB, círculo x segmento)
