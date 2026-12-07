from collections import deque

while True:

    n = int(input())

    if n == 0:
        break

    fila = deque(range(1, n + 1))

    descartadas = []

    while len(fila) > 1:

        descartadas.append(str(fila.popleft()))

        fila.append(fila.popleft())

    # CORRECAO: com n = 1 nao ha carta descartada, e o print com virgula
    # deixaria um espaco sobrando no fim ("Discarded cards: ").
    if descartadas:
        print("Discarded cards:", ", ".join(descartadas))
    else:
        print("Discarded cards:")
    print("Remaining card:", fila[0])