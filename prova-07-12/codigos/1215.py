# 1215 - Primeiro Dicionário de Andy
# Assunto: conjunto (set) + ordenação.
# Junta todas as palavras do texto, em minúsculas e sem repetir, e imprime
# em ordem alfabética.
#
# re é a biblioteca de expressões regulares. re.findall(r"[a-zA-Z]+", linha)
# devolve todas as sequências de letras da linha: "Hello, world" vira
# ['Hello', 'world'].
import re

# set não guarda repetidos
palavras = set()

while True:

    try:
        linha = input()
    except EOFError:
        break

    for palavra in re.findall(r"[a-zA-Z]+", linha):
        palavras.add(palavra.lower())

# sorted(set) devolve uma lista em ordem alfabética
for palavra in sorted(palavras):
    print(palavra)