# 1236 - Compactação de texto
# Assunto: varredura de sequências numa string.
# Três ou mais zeros seguidos viram "#" + chr(quantidade); três ou mais
# espaços viram "$" + chr(quantidade). Uma ou duas repetições ficam como
# estão. chr(número) devolve o caractere daquele código: chr(35) = "#".
import sys

# CORREÇÃO: com 128 a 255 repetições, chr(quantidade) vira um caractere fora do
# ASCII. Sem esta linha, o Python o imprime em UTF-8 (2 bytes) e a saída não bate
# com a esperada, que tem 1 byte por caractere. Os exemplos do enunciado não pegam
# isso porque as contagens deles são pequenas (35, 38 e 44).
sys.stdout.reconfigure(encoding="latin-1")

n = int(input())

for _ in range(n):

    texto = input()

    resultado = []
    i = 0

    # i anda pela linha; cada bloco abaixo consome uma sequência inteira
    while i < len(texto):

        # Contagem de zeros consecutivos
        if texto[i] == '0':

            inicio = i

            while i < len(texto) and texto[i] == '0':
                i += 1

            quantidade = i - inicio

            # Só compacta se houver pelo menos 3
            if quantidade >= 3:

                # Um caractere só guarda até 255: sequências maiores viram vários blocos
                while quantidade > 255:

                    resultado.append('#')
                    resultado.append(chr(255))

                    quantidade -= 255

                resultado.append('#')
                resultado.append(chr(quantidade))

            else:

                resultado.append('0' * quantidade)

        # Contagem de espaços consecutivos
        elif texto[i] == ' ':

            inicio = i

            while i < len(texto) and texto[i] == ' ':
                i += 1

            quantidade = i - inicio

            # Só compacta se houver pelo menos 3
            if quantidade >= 3:

                while quantidade > 255:

                    resultado.append('$')
                    resultado.append(chr(255))

                    quantidade -= 255

                resultado.append('$')
                resultado.append(chr(quantidade))

            else:

                resultado.append(' ' * quantidade)

        # Qualquer outro caractere
        else:

            resultado.append(texto[i])
            i += 1

    print(''.join(resultado))