# 1023 - Estiagem
# Assunto: dicionário (dict) + ordenação.
# Para cada cidade, agrupa os moradores pelo consumo por pessoa e calcula
# o consumo médio geral com 2 casas TRUNCADAS (sem arredondar).
#
# math.floor arredonda para baixo: math.floor(1328.57) = 1328.
import math

caso = 1

while True:

    n = int(input())

    if n == 0:
        break

    # CORREÇÃO: linha em branco só ENTRE dois casos (o enunciado proíbe no fim)
    if caso > 1:
        print()

    # consumo[consumo por pessoa] = quantos moradores consomem esse valor
    consumo = {}

    total_pessoas = 0
    total_consumo = 0

    for _ in range(n):

        pessoas, quantidade = map(int, input().split())

        total_pessoas += pessoas
        total_consumo += quantidade

        # "//" é a divisão inteira: o consumo por pessoa arredondado para baixo
        consumo_por_pessoa = quantidade // pessoas

        # dict.get(chave, 0) devolve o valor da chave, ou 0 se ela ainda não existe
        consumo[consumo_por_pessoa] = consumo.get(
            consumo_por_pessoa, 0
        ) + pessoas

    # items() devolve os pares (consumo, moradores); sorted ordena pelo consumo
    valores = sorted(consumo.items())

    print(f"Cidade# {caso}:")

    resultado = []

    for consumo_medio, pessoas in valores:
        resultado.append(
            f"{pessoas}-{consumo_medio}"
        )

    print(" ".join(resultado))

    # CORREÇÃO: o enunciado pede 2 casas SEM arredondar, ou seja, truncar.
    # Só com {media:.2f}, 186/14 = 13.2857 viraria 13.29 (o certo é 13.28).
    media = math.floor(total_consumo / total_pessoas * 100) / 100

    # :.2f formata com 2 casas decimais
    print(f"Consumo medio: {media:.2f} m3.")

    caso += 1