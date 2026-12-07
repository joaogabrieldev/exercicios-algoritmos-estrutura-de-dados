# 1112 - Schweisen
# Assunto: árvore de Fenwick 2D (BIT), soma em retângulo.
# "A n x y" soma n na posição (x, y); "P x1 y1 x2 y2" pergunta o total do
# retângulo, que é multiplicado pelo preço. A BIT faz as duas operações em
# O(log X * log Y), sem percorrer o retângulo inteiro. Para quando ler 0 0 0.
while True:
    X, Y, preco = map(int, input().split())

    if X == 0 and Y == 0 and preco == 0:
        break
    Q = int(input())

    # Matriz (X+1) x (Y+1): a BIT usa os índices a partir de 1
    bit = [[0] * (Y + 1) for _ in range(X + 1)]
    def atualizar(x, y, valor):
        # As coordenadas chegam a partir de 0 e a BIT começa em 1
        x += 1
        y += 1

        while x <= X:
            yy = y

            while yy <= Y:
                bit[x][yy] += valor
                # x & -x isola o último bit 1 de x: é o "pulo" de cada posição da BIT
                yy += yy & -yy

            x += x & -x
    # Soma de tudo de (0, 0) até (x, y)
    def consultar(x, y):
        x += 1
        y += 1

        resultado = 0

        while x > 0:
            yy = y

            while yy > 0:
                resultado += bit[x][yy]
                yy -= yy & -yy

            x -= x & -x

        return resultado
    # Inclusão-exclusão: o retângulo grande, menos as duas faixas, mais o
    # canto que foi tirado duas vezes
    def retangulo(x1, y1, x2, y2):
        return (
            consultar(x2, y2)
            - consultar(x1 - 1, y2)
            - consultar(x2, y1 - 1)
            + consultar(x1 - 1, y1 - 1)
        )
    for _ in range(Q):
        dados = input().split()

        if dados[0] == 'A':
            n = int(dados[1])
            x = int(dados[2])
            y = int(dados[3])

            atualizar(x, y, n)
        else:
            x1 = int(dados[1])
            y1 = int(dados[2])
            x2 = int(dados[3])
            y2 = int(dados[4])

            # CORREÇÃO: os cantos podem vir em qualquer ordem (o exemplo tem P 0 1 1 0).
            x1, x2 = min(x1, x2), max(x1, x2)
            y1, y2 = min(y1, y2), max(y1, y2)

            quantidade = retangulo(x1, y1, x2, y2)

            print(quantidade * preco)
    # Linha em branco depois de TODO caso, inclusive o último
    print()