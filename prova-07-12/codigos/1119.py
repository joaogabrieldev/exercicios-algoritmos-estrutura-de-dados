# 1119 - The Dole Queue (fila circular)
# Assunto: lista circular com um vetor de "ativos".
# Um contador anda k pessoas no sentido horário e o outro anda m no
# anti-horário, pulando quem já saiu. Cada rodada tira as pessoas
# escolhidas; se os dois escolherem a mesma, ela sai sozinha.
while True:

    n, k, m = map(int, input().split())

    if n == 0 and k == 0 and m == 0:
        break

    pessoas = list(range(1, n + 1))

    # True = pessoa ainda está na fila
    ativas = [True] * n

    pos_k = 0
    pos_m = n - 1

    quantidade = 0
    resultado = []

    while quantidade < n:

        # Contagem K no sentido horário
        contador = k

        # Conta k pessoas ATIVAS a partir de pos_k (quem já saiu não conta).
        # O % n faz a contagem dar a volta no círculo.
        while contador > 0:

            if ativas[pos_k]:
                contador -= 1

            if contador > 0:
                pos_k = (pos_k + 1) % n

        pessoa_k = pessoas[pos_k]

        # Contagem M no sentido anti-horário
        contador = m

        while contador > 0:

            if ativas[pos_m]:
                contador -= 1

            if contador > 0:
                pos_m = (pos_m - 1) % n

        pessoa_m = pessoas[pos_m]

        # As duas contagens encontraram a mesma pessoa
        if pessoa_k == pessoa_m:

            # CORREÇÃO: cada número ocupa 3 posições ("%3d")
            resultado.append(f"{pessoa_k:3d}")

            ativas[pos_k] = False

            quantidade += 1

        # Encontraram pessoas diferentes
        else:

            # CORREÇÃO: o par sai junto, sem vírgula entre os dois ("  4  8")
            resultado.append(f"{pessoa_k:3d}{pessoa_m:3d}")

            ativas[pos_k] = False
            ativas[pos_m] = False

            quantidade += 2

        # Continua a contagem a partir das próximas posições

        pos_k = (pos_k + 1) % n
        pos_m = (pos_m - 1) % n

    # Os grupos são separados por vírgula: "  4  8,  9  5, ..."
    print(",".join(resultado))