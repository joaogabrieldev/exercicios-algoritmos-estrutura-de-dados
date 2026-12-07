# 1100 - Movimentos do Cavalo (não existe no repositório do professor)
# Ideia: BFS (busca em largura). As 64 casas são os vértices e cada pulo
# em "L" é uma aresta. Como todo pulo custa 1, a primeira vez que a BFS
# chega no destino é pelo menor número de pulos (ela anda em "ondas").
#
# deque é uma fila: append() coloca no fim e popleft() tira da frente.
from collections import deque

# As 8 jogadas possíveis do cavalo: quanto ele anda em (coluna, linha)
pulos = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def bfs(origem, destino):
    distancia = {origem: 0}          # serve também como "visitados"
    fila = deque([origem])

    while fila:
        casa = fila.popleft()        # atende quem está na frente da fila

        if casa == destino:
            return distancia[casa]

        coluna, linha = casa

        for dc, dl in pulos:
            nova = (coluna + dc, linha + dl)

            # Só vale se a casa nova estiver dentro do tabuleiro 8x8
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

    # Pula linhas em branco
    if not linha.strip():
        continue

    a, b = linha.split()

    # "e2" vira (4, 1): letra -> coluna 0..7, número -> linha 0..7
    origem = (ord(a[0]) - ord('a'), int(a[1]) - 1)
    destino = (ord(b[0]) - ord('a'), int(b[1]) - 1)

    print(f"To get from {a} to {b} takes {bfs(origem, destino)} knight moves.")
