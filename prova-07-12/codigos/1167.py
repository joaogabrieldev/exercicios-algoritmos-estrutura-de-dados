while True:

    n = int(input())

    if n == 0:
        break

    criancas = []

    for _ in range(n):
        nome, valor = input().split()
        criancas.append([nome, int(valor)])

    # CORRECAO: a contagem seguinte usa a ficha da crianca que ACABOU DE SAIR
    # (o original usava a ficha de quem ficou no lugar dela) e comeca na
    # crianca ao lado de quem saiu. Impar = sentido da lista (posicao + 1),
    # par = sentido contrario (posicao - 1).
    posicao = 0
    valor = criancas[0][1]
    primeira = True

    while len(criancas) > 1:

        if valor % 2 == 1:
            # na 1a rodada conta a partir da crianca 1 (ao lado da 0);
            # depois, a partir de quem ocupou o lugar da que saiu
            inicio = posicao + 1 if primeira else posicao
            posicao = (inicio + valor - 1) % len(criancas)
        else:
            posicao = (posicao - valor) % len(criancas)

        primeira = False
        valor = criancas.pop(posicao)[1]

    print(f"Vencedor(a): {criancas[0][0]}")