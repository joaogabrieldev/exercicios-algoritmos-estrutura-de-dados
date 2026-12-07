from collections import deque
import heapq

while True:

    try:
        n = int(input())
    except EOFError:
        break

    pilha = []
    fila = deque()
    prioridade = []

    eh_pilha = True
    eh_fila = True
    eh_prioridade = True

    for _ in range(n):

        operacao, valor = map(int, input().split())

        if operacao == 1:

            # Inserção
            pilha.append(valor)
            fila.append(valor)
            heapq.heappush(prioridade, -valor)

        else:

            # Verificar PILHA
            if not pilha:
                eh_pilha = False
            else:
                removido = pilha.pop()

                if removido != valor:
                    eh_pilha = False

            # Verificar FILA
            if not fila:
                eh_fila = False
            else:
                removido = fila.popleft()

                if removido != valor:
                    eh_fila = False

            # Verificar FILA DE PRIORIDADE
            if not prioridade:
                eh_prioridade = False
            else:
                removido = -heapq.heappop(prioridade)

                if removido != valor:
                    eh_prioridade = False

    possibilidades = sum([
        eh_pilha,
        eh_fila,
        eh_prioridade
    ])

    if possibilidades == 0:
        print("impossible")

    elif possibilidades > 1:
        print("not sure")

    elif eh_pilha:
        print("stack")

    elif eh_fila:
        print("queue")

    else:
        print("priority queue")