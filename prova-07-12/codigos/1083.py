# ATENCAO: este arquivo NAO resolve o problema 1083 do beecrowd
# ("LEXSIM - Avaliador Sintatico e Lexico", que converte expressoes para
# posfixa e acusa "Lexical Error!" e "Syntax Error!"). Ele trata de
# transferencias entre reservas de bancos, outro problema. O repositorio do
# professor nao tem o enunciado (.png) desta atividade, entao o codigo foi
# mantido como esta e NAO foi conferido.
while True:

    B, N = map(int, input().split())

    if B == 0 and N == 0:
        break

    reservas = list(map(int, input().split()))

    for _ in range(N):

        A, C, V = map(int, input().split())

        reservas[A - 1] -= V
        reservas[C - 1] += V

    print(*reservas)