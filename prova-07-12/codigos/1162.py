# 1162 - Organizador de Vagões
# Assunto: ordenação contando trocas (insertion sort).
# Cada troca de dois vagões vizinhos fora de ordem conta 1. O total é
# o número de inversões da sequência.
casos = int(input())

for _ in range(casos):

    n = int(input())

    vagoes = list(map(int, input().split()))

    trocas = 0

    for i in range(1, n):

        j = i

        # Leva o vagão j para a esquerda enquanto ele for menor que o anterior
        while j > 0 and vagoes[j] < vagoes[j - 1]:

            # Troca os dois vizinhos (o Python troca numa linha só)
            vagoes[j], vagoes[j - 1] = vagoes[j - 1], vagoes[j]

            trocas += 1

            j -= 1

    print(f"Optimal train swapping takes {trocas} swaps.")