# 1087 - Dama
# Assunto: casos fixos (matemática).
# A dama anda quantas casas quiser na linha, na coluna ou na diagonal.
# Por isso a resposta é sempre 0, 1 ou 2 movimentos. Para quando ler 0 0 0 0.
while True:
    x1, y1, x2, y2 = map(int, input().split())

    if x1 == 0 and y1 == 0 and x2 == 0 and y2 == 0:
        break

    # Já está no destino
    if x1 == x2 and y1 == y2:
        print(0)

    # Mesma linha ou mesma coluna: 1 movimento
    elif x1 == x2 or y1 == y2:
        print(1)

    # Mesma diagonal: andou o mesmo tanto na horizontal e na vertical
    elif abs(x1 - x2) == abs(y1 - y2):
        print(1)

    # Qualquer outra casa: 2 movimentos (passando por uma casa intermediária)
    else:
        print(2)