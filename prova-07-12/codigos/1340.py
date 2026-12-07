# 1340 - Eu Posso Adivinhar a Estrutura de Dados!
# Assunto: pilha, fila e fila de prioridade ao mesmo tempo.
# Simula as três estruturas com as mesmas operações e elimina a que
# devolver um valor diferente do esperado. Lê até o fim do arquivo (EOF).
#
# heapq é um heap de MÍNIMO (heappop tira o menor). Para tirar o MAIOR
# primeiro, guardamos -valor e negamos de novo ao tirar.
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

    # Começa achando que pode ser qualquer uma das três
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
            # Remover de uma estrutura vazia já elimina ela
            if not pilha:
                eh_pilha = False
            else:
                # Pilha: sai o ÚLTIMO que entrou
                removido = pilha.pop()

                if removido != valor:
                    eh_pilha = False

            # Verificar FILA
            if not fila:
                eh_fila = False
            else:
                # Fila: sai o PRIMEIRO que entrou
                removido = fila.popleft()

                if removido != valor:
                    eh_fila = False

            # Verificar FILA DE PRIORIDADE
            if not prioridade:
                eh_prioridade = False
            else:
                # Fila de prioridade: sai o MAIOR (o sinal de menos desfaz o -valor)
                removido = -heapq.heappop(prioridade)

                if removido != valor:
                    eh_prioridade = False

    # True vale 1 e False vale 0: a soma diz quantas estruturas ainda são possíveis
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