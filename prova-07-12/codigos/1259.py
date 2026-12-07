# 1259 - Pares e Ímpares
# Assunto: ordenação.
# Primeiro os pares em ordem crescente, depois os ímpares em ordem decrescente.
n = int(input())

pares = []
impares = []

for _ in range(n):

    numero = int(input())

    # % 2 é o resto da divisão por 2: resto 0 = par
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

pares.sort()
# reverse=True ordena do maior para o menor
impares.sort(reverse=True)

for numero in pares:
    print(numero)

for numero in impares:
    print(numero)