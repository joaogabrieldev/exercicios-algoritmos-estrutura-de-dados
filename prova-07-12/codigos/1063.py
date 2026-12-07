# 1063 - Trilhos Novamente... Traçando Movimentos
# Assunto: pilha (a estação funciona como uma pilha).
# I = vagão entra na estação (empilha); R = vagão sai (desempilha).
# Os movimentos saem grudados (IIIRIRRR); se não der, imprime o que
# foi feito seguido de " Impossible". Para quando ler 0.
while True:
    n = int(input())
    if n == 0:
        break
    # split() separa as letras: "e t d a" vira ['e', 't', 'd', 'a']
    entrada = input().split()
    saida = input().split()
    pilha = []
    movimentos = []
    pos_entrada = 0
    pos_saida = 0

    # pos_saida = próximo vagão que precisa sair, na ordem pedida
    while pos_saida < n:

        # 1) Se ainda tem vagão chegando, ele entra na estação
        if pos_entrada < n:
            pilha.append(entrada[pos_entrada])
            movimentos.append("I")
            pos_entrada += 1

        # 2) Enquanto o topo da pilha for o próximo vagão pedido, ele sai
        while (
            pilha
            and pos_saida < n
            and pilha[-1] == saida[pos_saida]
        ):
            pilha.pop()
            movimentos.append("R")
            pos_saida += 1

        # 3) Todos já entraram e o topo não é o vagão pedido: impossível
        if pos_entrada == n:
            if pos_saida < n and (
                not pilha or pilha[-1] != saida[pos_saida]
            ):
                break
    # CORREÇÃO: os movimentos saem grudados (IIIRIRRR) e, quando não der,
    # imprime o que já foi feito seguido de " Impossible".
    if pos_saida == n:
        print("".join(movimentos))
    else:
        print("".join(movimentos) + " Impossible")
