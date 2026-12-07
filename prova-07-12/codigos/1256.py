casos = int(input())

for caso in range(casos):

    m, c = map(int, input().split())

    tabela = [[] for _ in range(m)]

    valores = list(map(int, input().split()))

    for valor in valores:

        posicao = valor % m

        tabela[posicao].append(valor)

    for i in range(m):

        print(f"{i} ->", end="")

        for valor in tabela[i]:

            print(f" {valor} ->", end="")

        # CORRECAO: toda linha termina com " \" (o "\\" no Python imprime uma barra so)
        print(" \\")

    if caso < casos - 1:
        print()