# Pinball Geométrico

Pinball construído apenas com formas geométricas: flippers que giram em torno de um pivô, bumpers que pulsam, barra giratória e alvos retangulares (AABB). Colisão círculo-segmento, círculo-círculo e AABB; a velocidade da superfície do flipper é transferida à bola.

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
- `entidades/`: uma classe por arquivo (alvo.py, barra.py, bola.py, brilho.py, bumper.py, flipper.py)
- `matriz.py`: matrizes 3x3 de translação, rotação e escala feitas à mão
- `colisao.py`: colisões feitas à mão (círculo, AABB, círculo x segmento)
