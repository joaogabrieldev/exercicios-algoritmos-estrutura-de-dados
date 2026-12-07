import math

caso = 1

while True:

    n = int(input())

    if n == 0:
        break

    # CORRECAO: linha em branco so ENTRE dois casos (o enunciado proibe no fim)
    if caso > 1:
        print()

    consumo = {}

    total_pessoas = 0
    total_consumo = 0

    for _ in range(n):

        pessoas, quantidade = map(int, input().split())

        total_pessoas += pessoas
        total_consumo += quantidade

        consumo_por_pessoa = quantidade // pessoas

        consumo[consumo_por_pessoa] = consumo.get(
            consumo_por_pessoa, 0
        ) + pessoas

    valores = sorted(consumo.items())

    print(f"Cidade# {caso}:")

    resultado = []

    for consumo_medio, pessoas in valores:
        resultado.append(
            f"{pessoas}-{consumo_medio}"
        )

    print(" ".join(resultado))

    # CORRECAO: o enunciado pede 2 casas SEM arredondar, ou seja, truncar.
    # {media:.2f} sozinho arredonda: 186/14 = 13.2857 viraria 13.29 (o certo e 13.28).
    media = math.floor(total_consumo / total_pessoas * 100) / 100

    print(f"Consumo medio: {media:.2f} m3.")

    caso += 1