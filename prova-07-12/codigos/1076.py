casos = int(input())

for _ in range(casos):
    inicio = int(input())

    v, a = map(int, input().split())

    arestas = set()

    for _ in range(a):
        x, y = map(int, input().split())

        aresta = tuple(sorted((x, y)))
        arestas.add(aresta)

    movimentos = len(arestas) * 2

    print(movimentos)