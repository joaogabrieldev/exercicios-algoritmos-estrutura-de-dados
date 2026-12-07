# 1069 - Diamantes e Areia
# Assunto: pilha.
# Cada "<" é empilhado; cada ">" que encontra um "<" na pilha forma
# um diamante. A areia (".") é ignorada.
n = int(input())

for _ in range(n):

    linha = input()

    pilha = []
    diamantes = 0

    for caractere in linha:

        if caractere == '<':
            pilha.append('<')

        elif caractere == '>':

            # Só forma diamante se houver um "<" esperando na pilha
            if pilha:
                pilha.pop()
                diamantes += 1

    print(diamantes)
    