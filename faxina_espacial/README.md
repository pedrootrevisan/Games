# Faxina Espacial

Uma sonda de limpeza orbital usa um braço mecânico articulado (ombro, cotovelo, garra) para recolher sucata espacial, desviando de fragmentos de satélites. Matrizes hierárquicas, colisão círculo-círculo e círculo-segmento.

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
- `entidades/`: uma classe por arquivo (detrito.py, estrela.py, explosao.py, fragmento.py, sonda.py)
- `matriz.py`: matrizes 3x3 de translação, rotação e escala feitas à mão
- `colisao.py`: colisões feitas à mão (círculo, AABB, círculo x segmento)
