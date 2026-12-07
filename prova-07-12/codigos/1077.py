# 1077 - Infixa para Posfixa
# Assunto: pilha de operadores.
# Letras e números vão direto para a saída. Os operadores esperam na pilha
# e saem quando chega um de prioridade menor ou igual, ou no fim.
# Exemplo: (A*2+c-d)/2 vira A2*c+d-2/
def prioridade(operador):

    # Quanto maior o número, maior a prioridade. "(" cai no return 0.
    if operador == "^":
        return 3

    if operador == "*" or operador == "/":
        return 2

    if operador == "+" or operador == "-":
        return 1

    return 0


n = int(input())

for _ in range(n):

    expressao = input().strip()

    pilha = []
    saida = []

    for caractere in expressao:

        # Operandos
        # isalnum() é True para letra ou número
        if caractere.isalnum():

            saida.append(caractere)

        # Abre parênteses
        elif caractere == "(":

            pilha.append(caractere)

        # Fecha parênteses
        elif caractere == ")":

            # Desempilha tudo até achar o "(" correspondente
            while pilha and pilha[-1] != "(":

                saida.append(pilha.pop())

            # Descarta o próprio "(" (ele não vai para a saída)
            if pilha:
                pilha.pop()

        # Operadores
        else:

            # Antes de empilhar, tira da pilha os operadores de prioridade maior ou
            # igual (eles precisam ser calculados antes)
            while (
                pilha
                and pilha[-1] != "("
                and prioridade(pilha[-1]) >= prioridade(caractere)
            ):

                saida.append(pilha.pop())

            pilha.append(caractere)

    # Esvazia a pilha
    while pilha:

        saida.append(pilha.pop())

    # join junta a lista numa string só, sem separador
    print("".join(saida))