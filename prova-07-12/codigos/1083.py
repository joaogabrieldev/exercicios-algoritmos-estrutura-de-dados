# ATENÇÃO: este arquivo NÃO resolve o problema 1083 do beecrowd
# ("LEXSIM - Avaliador Sintático e Léxico", que converte expressões para
# posfixa e acusa "Lexical Error!" e "Syntax Error!"). Ele trata de
# transferências entre reservas de bancos, outro problema. O repositório do
# professor não tem o enunciado (.png) desta atividade, então o código foi
# mantido como está e NÃO foi conferido.
while True:

    B, N = map(int, input().split())

    if B == 0 and N == 0:
        break

    reservas = list(map(int, input().split()))

    for _ in range(N):

        A, C, V = map(int, input().split())

        # O banco A transfere V para o banco C (as posições da lista começam em 0)
        reservas[A - 1] -= V
        reservas[C - 1] += V

    # print(*lista) imprime os itens separados por espaço
    print(*reservas)