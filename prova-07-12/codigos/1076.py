# 1076 - Desenhando Labirintos
# Assunto: grafo sem ciclo (árvore).
# Sem ciclo, para desenhar tudo e voltar ao início sem levantar a caneta,
# cada traço é feito 2 vezes (ida e volta). Resposta = 2 x número de
# arestas DIFERENTES.
casos = int(input())

for _ in range(casos):
    inicio = int(input())

    # v (vértices) é lido mas não é usado; a = quantidade de arestas
    v, a = map(int, input().split())

    # set guarda cada aresta uma vez só
    arestas = set()

    for _ in range(a):
        x, y = map(int, input().split())

        # sorted deixa "1 4" e "4 1" iguais: (1, 4). Assim a aresta repetida
        # não é contada duas vezes.
        aresta = tuple(sorted((x, y)))
        arestas.add(aresta)

    movimentos = len(arestas) * 2

    print(movimentos)