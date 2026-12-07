# 1025 - Onde está o Mármore?
# Assunto: ordenação + busca binária.
# Ordena os mármores e, para cada consulta, diz em que posição (contando
# a partir de 1) está a PRIMEIRA ocorrência do número.
#
# bisect_left(lista, x) faz busca binária numa lista ORDENADA e devolve a
# primeira posição onde x poderia entrar sem quebrar a ordem.
from bisect import bisect_left

caso = 1

# Lê casos até aparecer "0 0"
while True:
    n, q = map(int, input().split())

    if n == 0 and q == 0:
        break

    marmores = []

    for _ in range(n):
        marmores.append(int(input()))

    # A busca binária só funciona com a lista ordenada
    marmores.sort()

    print(f"CASE# {caso}:")

    for _ in range(q):
        numero = int(input())

        pos = bisect_left(marmores, numero)

        # pos < n evita erro quando o número é maior que todos (bisect devolve n).
        # marmores[pos] == numero confirma que o número existe de verdade.
        if pos < n and marmores[pos] == numero:
            # +1 porque o enunciado conta as posições a partir de 1
            print(f"{numero} found at {pos+1}")
        else:
            print(f"{numero} not found")

    caso += 1