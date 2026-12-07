# 1244 - Ordenação por Tamanho
# Assunto: ordenação estável.
# Ordena as palavras da maior para a menor. Palavras do mesmo tamanho
# mantêm a ordem em que apareceram.
n = int(input())

for _ in range(n):

    palavras = input().split()

    # key=len ordena pelo tamanho; reverse=True vai do maior para o menor.
    # O sort do Python é ESTÁVEL: nos empates, a ordem original é mantida.
    palavras.sort(key=len, reverse=True)

    print(" ".join(palavras))