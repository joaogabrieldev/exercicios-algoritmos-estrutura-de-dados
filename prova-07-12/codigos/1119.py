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

            # CORRECAO: cada numero ocupa 3 posicoes ("%3d")
            resultado.append(f"{pessoa_k:3d}")

            ativas[pos_k] = False

            quantidade += 1

        # Encontraram pessoas diferentes
        else:

            # CORRECAO: o par sai junto, sem virgula entre os dois ("  4  8")
            resultado.append(f"{pessoa_k:3d}{pessoa_m:3d}")

            ativas[pos_k] = False
            ativas[pos_m] = False

            quantidade += 2

        # Continua a contagem a partir das próximas posições

        pos_k = (pos_k + 1) % n
        pos_m = (pos_m - 1) % n

    print(",".join(resultado))