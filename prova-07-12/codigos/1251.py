# CORRECAO: a entrada NAO tem a quantidade de casos; vai ate o fim do arquivo (EOF).
caso = 0

while True:

    try:
        texto = input()
    except EOFError:
        break

    # linha em branco ENTRE dois conjuntos de saida
    if caso > 0:
        print()
    caso += 1

    frequencia = {}

    for caractere in texto:

        codigo = ord(caractere)

        if codigo not in frequencia:
            frequencia[codigo] = 0

        frequencia[codigo] += 1

    caracteres = list(frequencia.keys())

    caracteres.sort(
        key=lambda codigo: (frequencia[codigo], -codigo)
    )

    for codigo in caracteres:

        print(codigo, frequencia[codigo])
