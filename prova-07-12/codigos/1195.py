# 1195 - Árvore Binária de Busca
# Assunto: ABP + percursos prefixo, infixo e posfixo.
# Inserção: menor vai para a esquerda, maior vai para a direita.
# Os três percursos são a mesma recursão; só muda a linha do append:
# antes das chamadas (pré), no meio (in) ou depois (pós).
#
# Cada nó guarda o valor e os dois filhos (None = sem filho).
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


def inserir(raiz, valor):
    # Achou um lugar vazio: o valor novo vira um nó aqui
    if raiz is None:
        return No(valor)

    # Menor desce pela esquerda; maior desce pela direita
    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    elif valor > raiz.valor:
        raiz.direita = inserir(raiz.direita, valor)

    return raiz


# Prefixa: raiz, esquerda, direita
def pre_ordem(raiz, resultado):
    if raiz is not None:
        resultado.append(str(raiz.valor))
        pre_ordem(raiz.esquerda, resultado)
        pre_ordem(raiz.direita, resultado)


# Infixa: esquerda, raiz, direita (numa ABP sai em ordem crescente)
def em_ordem(raiz, resultado):
    if raiz is not None:
        em_ordem(raiz.esquerda, resultado)
        resultado.append(str(raiz.valor))
        em_ordem(raiz.direita, resultado)


# Posfixa: esquerda, direita, raiz
def pos_ordem(raiz, resultado):
    if raiz is not None:
        pos_ordem(raiz.esquerda, resultado)
        pos_ordem(raiz.direita, resultado)
        resultado.append(str(raiz.valor))


casos = int(input())

for caso in range(1, casos + 1):
    n = int(input())
    valores = list(map(int, input().split()))

    # Começa com a árvore vazia e insere os valores na ordem da entrada
    raiz = None

    for valor in valores:
        raiz = inserir(raiz, valor)

    pre = []
    inf = []
    pos = []

    pre_ordem(raiz, pre)
    em_ordem(raiz, inf)
    pos_ordem(raiz, pos)

    print(f"Case {caso}:")
    # Rótulos exatos do enunciado: "Pre.: ", "In..: " e "Post: "
    print("Pre.: " + " ".join(pre))
    print("In..: " + " ".join(inf))
    print("Post: " + " ".join(pos))
    # Linha em branco depois de TODO caso, inclusive o último
    print()