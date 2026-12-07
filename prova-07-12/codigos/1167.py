# 1167 - Acampamento de Férias
# Assunto: lista circular (problema de Josefo).
# A criança sorteada sai do círculo, e o valor da ficha DELA define a
# próxima contagem: ímpar anda num sentido, par anda no outro. A última
# que sobrar vence.
while True:

    n = int(input())

    if n == 0:
        break

    criancas = []

    for _ in range(n):
        nome, valor = input().split()
        # Cada criança é [nome, valor da ficha]
        criancas.append([nome, int(valor)])

    # CORREÇÃO: a contagem seguinte usa a ficha da criança que ACABOU DE SAIR
    # (o original usava a ficha de quem ficou no lugar dela) e começa na
    # criança ao lado de quem saiu. Ímpar = sentido da lista (posição + 1),
    # par = sentido contrário (posição - 1).
    posicao = 0
    valor = criancas[0][1]
    primeira = True

    while len(criancas) > 1:

        if valor % 2 == 1:
            # Na 1ª rodada, conta a partir da criança 1 (ao lado da 0);
            # depois, a partir de quem ocupou o lugar da que saiu.
            inicio = posicao + 1 if primeira else posicao
            posicao = (inicio + valor - 1) % len(criancas)
        else:
            # Par: anda para trás. O % com número negativo dá a volta: -1 % 5 = 4
            posicao = (posicao - valor) % len(criancas)

        primeira = False
        # pop tira a criança da lista e devolve ela; [1] pega o valor da ficha
        valor = criancas.pop(posicao)[1]

    print(f"Vencedor(a): {criancas[0][0]}")