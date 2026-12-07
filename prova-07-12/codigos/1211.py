# 1211 - Lista Telefônica Econômica
# Assunto: ordenação + prefixo comum.
# Ordenando os telefones, cada número fica ao lado do mais parecido com
# ele. A economia é a soma dos dígitos iniciais iguais aos do número anterior.
# Lê casos até o fim do arquivo (EOF).
while True:

    try:
        n = int(input())
    except EOFError:
        break

    telefones = []

    for _ in range(n):
        telefones.append(input().strip())

    telefones.sort()

    economia = 0

    for i in range(1, n):

        anterior = telefones[i - 1]
        atual = telefones[i]

        j = 0

        # Conta quantos dígitos do começo são iguais aos do número anterior
        while j < len(atual) and atual[j] == anterior[j]:
            j += 1

        economia += j

    print(economia)