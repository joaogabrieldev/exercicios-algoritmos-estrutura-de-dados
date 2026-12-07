def pode_ligar(a, b):
    return (a == 'B' and b == 'S') or \
           (a == 'S' and b == 'B') or \
           (a == 'C' and b == 'F') or \
           (a == 'F' and b == 'C')

# CORRECAO: a versao do repositorio usava programacao dinamica (DP), que liga
# bases "pulando" as do meio. Para "SFBC" ela ligava S com B e dava 1, mas o
# certo e 0: quando um trecho dobra, TODAS as bases dele precisam se ligar.
# Isso e o mesmo que conferir parenteses: usa PILHA.
while True:
    try:
        fita = input().strip()
    except EOFError:
        break

    pilha = []
    ligacoes = 0

    for base in fita:
        # a base nova liga com a do topo? entao as duas somem (como "(" com ")")
        if pilha and pode_ligar(pilha[-1], base):
            pilha.pop()
            ligacoes += 1
        else:
            pilha.append(base)

    print(ligacoes)
