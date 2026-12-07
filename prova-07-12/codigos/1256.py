# 1256 - Tabelas Hash
# Assunto: tabela hash com encadeamento.
# Cada chave vai para a posição chave % m (resto da divisão) e entra no
# fim da lista daquela posição. Cada linha da saída fica assim:
# "2 -> 2 -> 51 -> 86 -> \" (a posição, as chaves e uma barra no fim).
casos = int(input())

for caso in range(casos):

    m, c = map(int, input().split())

    # Uma lista vazia para cada posição. Não use [[]] * m: as m posições
    # seriam a MESMA lista.
    tabela = [[] for _ in range(m)]

    valores = list(map(int, input().split()))

    for valor in valores:

        # Função de hash: o resto da divisão por m
        posicao = valor % m

        tabela[posicao].append(valor)

    for i in range(m):

        # end="" não pula linha: o resto vai sendo impresso na mesma linha
        print(f"{i} ->", end="")

        for valor in tabela[i]:

            print(f" {valor} ->", end="")

        # CORREÇÃO: toda linha termina com " \" (o "\\" no Python imprime uma barra só)
        print(" \\")

    # Linha em branco só ENTRE dois casos
    if caso < casos - 1:
        print()