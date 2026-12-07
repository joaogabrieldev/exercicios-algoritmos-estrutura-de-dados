class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None


def inserir(raiz, valor):
    if raiz is None:
        return No(valor)

    if valor < raiz.valor:
        raiz.esq = inserir(raiz.esq, valor)
    elif valor > raiz.valor:
        raiz.dir = inserir(raiz.dir, valor)

    return raiz


def buscar(raiz, valor):
    if raiz is None:
        return False

    if raiz.valor == valor:
        return True

    if valor < raiz.valor:
        return buscar(raiz.esq, valor)

    return buscar(raiz.dir, valor)


def percurso(raiz, tipo, resultado):
    if raiz is None:
        return

    if tipo == "PREFIXA":
        resultado.append(raiz.valor)

    percurso(raiz.esq, tipo, resultado)

    if tipo == "INFIXA":
        resultado.append(raiz.valor)

    percurso(raiz.dir, tipo, resultado)

    if tipo == "POSFIXA":
        resultado.append(raiz.valor)


raiz = None

while True:
    try:
        comando = input().split()
    except EOFError:
        break

    if comando[0] == "I":
        raiz = inserir(raiz, comando[1])

    elif comando[0] == "P":
        if buscar(raiz, comando[1]):
            print(comando[1], "existe")
        else:
            print(comando[1], "nao existe")

    else:
        resultado = []
        percurso(raiz, comando[0], resultado)
        print(" ".join(resultado))