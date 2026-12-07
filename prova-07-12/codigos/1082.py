# 1082 - Componentes Conexos
# Assunto: grafo + DFS (busca em profundidade).
# Cada DFS iniciada num vértice ainda não visitado descobre um componente
# (uma "ilha"). Os vértices de cada componente saem em ordem alfabética.
def dfs(grafo, vertice, visitados, componente):
    # Marca como visitado para não passar de novo (o grafo pode ter ciclo)
    visitados.add(vertice)
    componente.append(vertice)

    # Vai fundo em cada vizinho ainda não visitado (a recursão faz o papel da pilha)
    for vizinho in grafo[vertice]:
        if vizinho not in visitados:
            dfs(grafo, vizinho, visitados, componente)


casos = int(input())

for caso in range(1, casos + 1):
    v, e = map(int, input().split())

    # Lista de adjacência: grafo['a'] = lista de vizinhos de 'a'
    grafo = {}

    # Os vértices são as v primeiras letras: chr(ord('a') + i) dá 'a', 'b', 'c'...
    for i in range(v):
        letra = chr(ord('a') + i)
        grafo[letra] = []

    for _ in range(e):
        a, b = input().split()

        # Grafo não direcionado: a aresta vale nos dois sentidos
        grafo[a].append(b)
        grafo[b].append(a)

    visitados = set()
    componentes = []

    # Percorre os vértices em ordem; cada um ainda não visitado começa uma
    # DFS nova, ou seja, um componente novo
    for vertice in sorted(grafo):
        if vertice not in visitados:
            componente = []

            dfs(grafo, vertice, visitados, componente)

            componente.sort()
            componentes.append(componente)

    print(f"Case #{caso}:")

    for componente in componentes:
        # Cada componente termina com vírgula: "a,c,"
        print(",".join(componente) + ",")

    print(f"{len(componentes)} connected components")
    # Linha em branco depois de TODO caso, inclusive o último
    print()