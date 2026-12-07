import sys

# CORRECAO: com 128 a 255 repeticoes, chr(quantidade) vira um caractere fora do
# ASCII. Sem esta linha, o Python o imprime em UTF-8 (2 bytes) e a saida nao bate
# com a esperada, que tem 1 byte por caractere. Os exemplos do enunciado nao pegam
# isso porque as contagens deles sao pequenas (35, 38 e 44).
sys.stdout.reconfigure(encoding="latin-1")

n = int(input())

for _ in range(n):

    texto = input()

    resultado = []
    i = 0

    while i < len(texto):

        # Contagem de zeros consecutivos
        if texto[i] == '0':

            inicio = i

            while i < len(texto) and texto[i] == '0':
                i += 1

            quantidade = i - inicio

            # Só compacta se houver pelo menos 3
            if quantidade >= 3:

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