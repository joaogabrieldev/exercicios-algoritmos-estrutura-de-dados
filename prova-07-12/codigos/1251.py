# 1251 - Diga-me a Frequência
# Assunto: dicionário (dict) + ordenação com tupla.
# Conta quantas vezes cada caractere aparece e imprime "código ASCII" e
# "frequência": menor frequência primeiro; no empate, maior código primeiro.
#
# CORREÇÃO: a entrada NÃO tem a quantidade de casos; vai até o fim do arquivo (EOF).
caso = 0

while True:

    try:
        texto = input()
    except EOFError:
        break

    # Linha em branco ENTRE dois conjuntos de saída
    if caso > 0:
        print()
    caso += 1

    frequencia = {}

    for caractere in texto:

        # ord('A') = 65: o código ASCII do caractere
        codigo = ord(caractere)

        if codigo not in frequencia:
            frequencia[codigo] = 0

        frequencia[codigo] += 1

    caracteres = list(frequencia.keys())

    # A chave é uma tupla: ordena pela frequência e, no empate, por -codigo
    # (o sinal de menos inverte a ordem: maior código primeiro)
    caracteres.sort(
        key=lambda codigo: (frequencia[codigo], -codigo)
    )

    for codigo in caracteres:

        print(codigo, frequencia[codigo])
