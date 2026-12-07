# 1100 - Movimentos do Cavalo (nao existe no repositorio do professor)
# Ideia: BFS (busca em largura). As 64 casas sao os vertices e cada pulo
# em "L" e uma aresta. Como todo pulo custa 1, a primeira vez que a BFS
# chega no destino e pelo menor numero de pulos (ela anda em "ondas").
from collections import deque

pulos = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def bfs(origem, destino):
    distancia = {origem: 0}          # serve tambem como "visitados"
    fila = deque([origem])

    while fila:
        casa = fila.popleft()        # atende quem esta na frente da fila

        if casa == destino:
            return distancia[casa]

        coluna, linha = casa

        for dc, dl in pulos:
            nova = (coluna + dc, linha + dl)

            dentro = 0 <= nova[0] < 8 and 0 <= nova[1] < 8

            if dentro and nova not in distancia:
                distancia[nova] = distancia[casa] + 1
                fila.append(nova)

    return -1


while True:
    try:
        linha = input()
    except EOFError:
        break

    if not linha.strip():
        continue

    a, b = linha.split()

    # "e2" vira (4, 1): letra -> coluna 0..7, numero -> linha 0..7
    origem = (ord(a[0]) - ord('a'), int(a[1]) - 1)
    destino = (ord(b[0]) - ord('a'), int(b[1]) - 1)

    print(f"To get from {a} to {b} takes {bfs(origem, destino)} knight moves.")
