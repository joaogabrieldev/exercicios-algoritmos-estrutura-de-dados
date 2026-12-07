import re

palavras = set()

while True:

    try:
        linha = input()
    except EOFError:
        break

    for palavra in re.findall(r"[a-zA-Z]+", linha):
        palavras.add(palavra.lower())

for palavra in sorted(palavras):
    print(palavra)