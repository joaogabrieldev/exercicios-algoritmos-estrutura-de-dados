# 1242 - Ácido Ribonucleico Alienígena
# Assunto: pilha (igual a conferir parênteses).
# B liga com S e C liga com F. Se a base nova liga com a do topo da pilha,
# as duas se ligam e saem; senão, a base nova é empilhada.
def pode_ligar(a, b):
    return (a == 'B' and b == 'S') or \
           (a == 'S' and b == 'B') or \
           (a == 'C' and b == 'F') or \
           (a == 'F' and b == 'C')

# CORREÇÃO: a versão do repositório usava programação dinâmica (DP), que liga
# bases "pulando" as do meio. Para "SFBC" ela ligava S com B e dava 1, mas o
# certo é 0: quando um trecho dobra, TODAS as bases dele precisam se ligar.
# Isso é o mesmo que conferir parênteses: usa PILHA.
while True:
    try:
        fita = input().strip()
    except EOFError:
        break

    pilha = []
    ligacoes = 0

    for base in fita:
        # A base nova liga com a do topo? Então as duas somem (como "(" com ")")
        if pilha and pode_ligar(pilha[-1], base):
            pilha.pop()
            ligacoes += 1
        else:
            pilha.append(base)

    print(ligacoes)
