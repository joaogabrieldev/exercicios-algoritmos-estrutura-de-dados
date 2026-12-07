# 1200 - Operações em ABP I
# Assunto: ABP com letras.
# Comandos: "I x" insere, "P x" pesquisa e INFIXA, PREFIXA e POSFIXA
# imprimem a árvore. Lê até o fim do arquivo (EOF). As letras são
# comparadas pela ordem ASCII (maiúsculas vêm antes das minúsculas).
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


# Busca: compara com o nó e desce por um lado só, descartando o outro
def buscar(raiz, valor):
    if raiz is None:
        return False

    if raiz.valor == valor:
        return True

    if valor < raiz.valor:
        return buscar(raiz.esq, valor)

    return buscar(raiz.dir, valor)


# Um percurso só para os três tipos: muda o momento em que o nó entra
# no resultado (antes, entre ou depois das duas chamadas)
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

    # comando[0] é o tipo; comando[1] é a letra (quando existe). "I" não imprime nada.
    if comando[0] == "I":
        raiz = inserir(raiz, comando[1])

    elif comando[0] == "P":
        if buscar(raiz, comando[1]):
            print(comando[1], "existe")
        else:
            # Saída sem acento, como no enunciado
            print(comando[1], "nao existe")

    # Os outros comandos são INFIXA, PREFIXA ou POSFIXA
    else:
        resultado = []
        percurso(raiz, comando[0], resultado)
        print(" ".join(resultado))