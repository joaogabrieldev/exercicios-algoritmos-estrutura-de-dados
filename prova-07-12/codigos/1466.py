# 1466 - Percurso em Árvore por Nível
# Assunto: ABP + BFS (busca em largura).
# Monta a ABP e imprime os nós nível por nível, da esquerda para a direita.
#
# deque é uma fila: append() coloca no fim e popleft() tira da frente.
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


# A fila começa com a raiz. Cada nó atendido manda os filhos para o fim
# da fila, então um nível inteiro sai antes do próximo.
def percurso_nivel(raiz):
    fila = deque()
    fila.append(raiz)

    resultado = []

    while fila:
        # Atende quem está na frente da fila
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
    # Linha em branco depois de TODO caso, inclusive o último
    print()