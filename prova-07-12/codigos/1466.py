from collections import deque

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


def inserir(raiz, valor):
    if raiz is None:
        return No(valor)

    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    else:
        raiz.direita = inserir(raiz.direita, valor)

    return raiz


def percurso_nivel(raiz):
    fila = deque()
    fila.append(raiz)

    resultado = []

    while fila:
        atual = fila.popleft()

        resultado.append(str(atual.valor))

        if atual.esquerda is not None:
            fila.append(atual.esquerda)

        if atual.direita is not None:
            fila.append(atual.direita)

    return resultado


casos = int(input())

for caso in range(1, casos + 1):
    n = int(input())
    valores = list(map(int, input().split()))

    raiz = None

    for valor in valores:
        raiz = inserir(raiz, valor)

    resultado = percurso_nivel(raiz)

    print(f"Case {caso}:")
    print(" ".join(resultado))
    print()