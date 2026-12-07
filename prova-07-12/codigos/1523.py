while True:

    n, capacidade = map(int, input().split())

    if n == 0 and capacidade == 0:
        break

    carros = []

    for _ in range(n):
        entrada, saida = map(int, input().split())
        carros.append((entrada, saida))

    carros.sort()

    pilha = []
    possivel = True

    for entrada, saida in carros:

        # Antes de entrar, retire os carros
        # que já possuem horário de saída.
        while pilha and pilha[-1] <= entrada:
            pilha.pop()

        # Verifica a capacidade
        if len(pilha) >= capacidade:
            possivel = False
            break

        # O carro entra
        pilha.append(saida)

        # Se o carro do topo possui saída anterior
        # à saída de algum carro que está abaixo,
        # a ordem não pode ser respeitada.
        # CORRECAO: o original tinha "pass" aqui e nunca marcava como impossivel.
        # Se o carro que entrou sai DEPOIS do que esta logo abaixo dele, ele
        # bloqueia a saida daquele carro (o estacionamento e uma pilha).
        if len(pilha) >= 2 and pilha[-1] > pilha[-2]:
            possivel = False
            break

    print("Sim" if possivel else "Nao")