def prioridade(operador):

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
        if caractere.isalnum():

            saida.append(caractere)

        # Abre parênteses
        elif caractere == "(":

            pilha.append(caractere)

        # Fecha parênteses
        elif caractere == ")":

            while pilha and pilha[-1] != "(":

                saida.append(pilha.pop())

            if pilha:
                pilha.pop()

        # Operadores
        else:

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

    print("".join(saida))