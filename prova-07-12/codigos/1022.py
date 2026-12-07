# 1022 - TDA Racional
# Assunto: frações.
# Para cada linha "N1 / D1 op N2 / D2", imprime o resultado sem simplificar
# e depois simplificado: "10/8 = 5/4".
#
# gcd = máximo divisor comum (biblioteca math). Exemplo: gcd(10, 8) = 2.
from math import gcd

n = int(input())

for _ in range(n):

    # split() separa pelos espaços: "1 / 2 + 3 / 4" vira 7 pedaços.
    # Os "_" guardam as barras "/", que não são usadas.
    n1, _, d1, operador, n2, _, d2 = input().split()

    n1 = int(n1)
    d1 = int(d1)
    n2 = int(n2)
    d2 = int(d2)

    # Fórmulas de frações. Exemplo: a/b + c/d = (a*d + c*b) / (b*d)
    if operador == "+":
        numerador = n1 * d2 + n2 * d1
        denominador = d1 * d2

    elif operador == "-":
        numerador = n1 * d2 - n2 * d1
        denominador = d1 * d2

    elif operador == "*":
        numerador = n1 * n2
        denominador = d1 * d2

    else:  # divisão
        numerador = n1 * d2
        denominador = d1 * n2

    # Guarda o resultado original
    original_numerador = numerador
    original_denominador = denominador

    # Simplificação
    divisor = gcd(
        abs(numerador),
        abs(denominador)
    )

    # Divide os dois pelo MDC ("//" é a divisão inteira)
    numerador //= divisor
    denominador //= divisor

    # Mantém o sinal no numerador
    if denominador < 0:
        numerador *= -1
        denominador *= -1

    print(
        f"{original_numerador}/{original_denominador} = "
        f"{numerador}/{denominador}"
    )