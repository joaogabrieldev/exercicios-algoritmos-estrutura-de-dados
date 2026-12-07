# 1194 - Prefixa, Infixa e Posfixa
# Assunto: reconstruir a árvore a partir de dois percursos.
# O 1º da prefixa é a raiz. Na infixa, o que fica à esquerda da raiz é a
# subárvore esquerda e o que fica à direita é a direita. Repetindo isso
# em cada lado e anotando a raiz por último, sai a posfixa.
def construir(pre, posicoes, inicio, fim, resultado, indice):
    # Trecho vazio da infixa: não há nó aqui
    if inicio > fim:
        return

    # O próximo da prefixa é a raiz deste trecho. indice é uma lista de um item
    # para que todas as chamadas recursivas avancem o mesmo contador.
    raiz = pre[indice[0]]
    indice[0] += 1

    # Posição da raiz na infixa: divide o trecho em esquerda e direita
    meio = posicoes[raiz]

    construir(pre, posicoes, inicio, meio - 1, resultado, indice)
    construir(pre, posicoes, meio + 1, fim, resultado, indice)

    # Posfixa: esquerda, direita e a raiz por ÚLTIMO
    resultado.append(raiz)


casos = int(input())

for _ in range(casos):
    # Tudo vem numa linha só: "6 ABCDEF CBAEDF"
    n, prefixa, infixa = input().split()

    n = int(n)

    # posicoes[letra] = índice da letra na infixa (acha a raiz sem precisar procurar)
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