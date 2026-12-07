def construir(pre, posicoes, inicio, fim, resultado, indice):
    if inicio > fim:
        return

    raiz = pre[indice[0]]
    indice[0] += 1

    meio = posicoes[raiz]

    construir(pre, posicoes, inicio, meio - 1, resultado, indice)
    construir(pre, posicoes, meio + 1, fim, resultado, indice)

    resultado.append(raiz)


casos = int(input())

for _ in range(casos):
    n, prefixa, infixa = input().split()

    n = int(n)

    posicoes = {}

    for i in range(n):
        posicoes[infixa[i]] = i

    resultado = []

    construir(
        prefixa,
        posicoes,
        0,
        n - 1,
        resultado,
        [0]
    )

    print("".join(resultado))