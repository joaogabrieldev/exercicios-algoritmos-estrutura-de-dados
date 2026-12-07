def dfs(grafo, vertice, visitados, componente):
    visitados.add(vertice)
    componente.append(vertice)

    for vizinho in grafo[vertice]:
        if vizinho not in visitados:
            dfs(grafo, vizinho, visitados, componente)


casos = int(input())

for caso in range(1, casos + 1):
    v, e = map(int, input().split())

    grafo = {}

    for i in range(v):
        letra = chr(ord('a') + i)
        grafo[letra] = []

    for _ in range(e):
        a, b = input().split()

        grafo[a].append(b)
        grafo[b].append(a)

    visitados = set()
    componentes = []

    for vertice in sorted(grafo):
        if vertice not in visitados:
            componente = []

            dfs(grafo, vertice, visitados, componente)

            componente.sort()
            componentes.append(componente)

    print(f"Case #{caso}:")

    for componente in componentes:
        print(",".join(componente) + ",")

    print(f"{len(componentes)} connected components")
    print()