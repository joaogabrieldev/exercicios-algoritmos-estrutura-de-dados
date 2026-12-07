# 1088 - Bolhas e Baldes
# Assunto: merge sort contando inversões.
# Cada jogada desfaz exatamente uma inversão (par fora de ordem). Por isso,
# quem ganha depende só da PARIDADE do total de inversões: par = Carlos,
# ímpar = Marcelo. O merge sort conta as inversões em O(n log n).
def merge_sort(vetor):

    # Lista com 0 ou 1 elemento já está ordenada e não tem inversões
    if len(vetor) <= 1:
        return vetor, 0

    meio = len(vetor) // 2

    # Divide ao meio, ordena cada metade e soma as inversões de dentro delas
    esquerda, inv_esquerda = merge_sort(vetor[:meio])
    direita, inv_direita = merge_sort(vetor[meio:])

    resultado = []

    i = 0
    j = 0

    inversoes = inv_esquerda + inv_direita

    # Intercala as duas metades ordenadas (o "merge")
    while i < len(esquerda) and j < len(direita):

        if esquerda[i] <= direita[j]:

            resultado.append(esquerda[i])
            i += 1

        else:

            resultado.append(direita[j])

            # Todos os elementos restantes
            # da esquerda são maiores
            inversoes += len(esquerda) - i

            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])

    return resultado, inversoes


while True:

    # CORREÇÃO: o N e a sequência vêm na MESMA linha ("5 1 5 3 4 2").
    # O original lia o N sozinho com int(input()) e quebrava.
    dados = list(map(int, input().split()))

    n = dados[0]

    if n == 0:
        break

    vetor = dados[1:]

    # Só o número de inversões importa (a lista ordenada é ignorada com "_")
    _, inversoes = merge_sort(vetor)

    if inversoes % 2 == 0:
        print("Carlos")
    else:
        print("Marcelo")