# 1523 - Estacionamento Linear
# Assunto: pilha.
# O estacionamento é um corredor com uma entrada só: o último carro que
# entra é o primeiro que pode sair. A pilha guarda o horário de saída
# de cada carro. É impossível se faltar vaga ou se um carro bloquear
# a saída de outro.
while True:

    n, capacidade = map(int, input().split())

    if n == 0 and capacidade == 0:
        break

    carros = []

    for _ in range(n):
        entrada, saida = map(int, input().split())
        carros.append((entrada, saida))

    # Ordena pelo horário de chegada (o 1º item de cada tupla)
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
        # CORREÇÃO: o original tinha "pass" aqui e nunca marcava como impossível.
        # Se o carro que entrou sai DEPOIS do que está logo abaixo dele, ele
        # bloqueia a saída daquele carro (o estacionamento é uma pilha).
        if len(pilha) >= 2 and pilha[-1] > pilha[-2]:
            possivel = False
            break

    print("Sim" if possivel else "Nao")