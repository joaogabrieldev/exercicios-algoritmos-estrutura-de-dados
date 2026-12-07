# 1258 - Camisetas
# Assunto: ordenação com vários critérios.
# Ordena por cor, depois por tamanho (P, M, G) e depois por nome.
caso = 0

while True:

    n = int(input())

    if n == 0:
        break

    # CORREÇÃO: linha em branco só ENTRE dois casos, não depois do último
    if caso > 0:
        print()
    caso += 1

    camisetas = []

    for _ in range(n):

        nome = input()
        cor, tamanho = input().split()

        camisetas.append((cor, tamanho, nome))

    # A chave é uma tupla (cor, tamanho, nome): compara a cor; no empate, o
    # tamanho; no empate, o nome. O dict troca P, M, G por 0, 1, 2 para o
    # tamanho sair nessa ordem.
    camisetas.sort(
        key=lambda x: (
            x[0],
            {"P": 0, "M": 1, "G": 2}[x[1]],
            x[2]
        )
    )

    for cor, tamanho, nome in camisetas:

        print(cor, tamanho, nome)
