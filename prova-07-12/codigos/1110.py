# 1110 - Jogando Cartas Fora
# Assunto: fila (deque).
# Enquanto houver 2 ou mais cartas: descarta a do topo e manda a
# seguinte para o fim do monte.
#
# deque(range(1, n + 1)) cria a fila 1, 2, ..., n. popleft() tira da
# frente e append() coloca no fim.
from collections import deque

while True:

    n = int(input())

    if n == 0:
        break

    fila = deque(range(1, n + 1))

    descartadas = []

    while len(fila) > 1:

        # Descarta a carta do topo
        descartadas.append(str(fila.popleft()))

        # A carta seguinte vai para o fim do monte
        fila.append(fila.popleft())

    # CORREÇÃO: com n = 1 não há carta descartada, e o print com vírgula
    # deixaria um espaço sobrando no fim ("Discarded cards: ").
    if descartadas:
        print("Discarded cards:", ", ".join(descartadas))
    else:
        print("Discarded cards:")
    print("Remaining card:", fila[0])