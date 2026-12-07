# Cola da prova prática · Algoritmos e Estrutura de Dados (07/12)

Todas as 33 atividades: as 19 questões da prova e as outras 14 do repositório do professor (branch `Códigos-do-Segundo-Bimestre`), com o código dele já corrigido onde tinha bug. Todos os arquivos têm comentários explicando a ideia, a lógica de cada bloco e as bibliotecas usadas, e cada correção está marcada com um comentário `# CORREÇÃO`. O 1100 não existe no repositório e foi escrito do zero.

Cada código foi testado com o exemplo do enunciado (quando o repositório tem o .png) e com 120 entradas aleatórias, comparando com uma segunda solução escrita de forma independente (no 1100, as 4.096 combinações de casas). A exceção é o 1083: o arquivo não corresponde ao enunciado e não foi conferido.

**Onde estão os arquivos:** os 33 códigos ficam em [`prova-07-12/codigos/`](prova-07-12/codigos/), um arquivo por atividade (`1023.py`, `1063.py`...). Os arquivos `Aula_*.py` aqui da raiz são os exercícios das aulas, com os comentários do pull request #1.

## Situação das 19 questões da prova

| Questão | Título | Assunto | Código do professor |
|---|---|---|---|
| 1023 | Estiagem | dict + ordenação | ❌ BUG: arredondamento e linha em branco |
| 1063 | Trilhos Novamente... Traçando Movimentos | Pilha (estação de trem) | ❌ BUG de formato |
| 1076 | Desenhando Labirintos | Grafo sem ciclo | ✅ Correto |
| 1077 | Infixa para Posfixa | Pilha de operadores | ✅ Correto |
| 1082 | Componentes Conexos | DFS | ✅ Correto |
| 1087 | Dama | Casos fixos | ✅ Correto |
| 1100 | Movimentos do Cavalo | BFS em grade | ❌ NÃO EXISTE no repositório (usar o desta cola) |
| 1112 | Schweisen | BIT 2D (soma em retângulo) | ❌ BUG de lógica |
| 1194 | Prefixa, Infixa e Posfixa | Reconstruir árvore | ✅ Correto |
| 1195 | Árvore Binária de Busca | ABP + 3 percursos | ✅ Correto |
| 1200 | Operações em ABP I | ABP com letras | ✅ Correto |
| 1236 | Compactação de texto | Varredura de sequências | ⚠️ Correto nos exemplos (1 detalhe) |
| 1242 | Ácido Ribonucleico Alienígena | Pilha (pares que se anulam) | ❌ BUG de lógica (algoritmo errado) |
| 1244 | Ordenação por Tamanho | sort estável | ✅ Correto |
| 1251 | Diga-me a Frequência | dict + sort com tupla | ❌ BUG: quebra ao rodar |
| 1256 | Tabelas Hash | Hash com encadeamento | ❌ BUG de formato |
| 1258 | Camisetas | sort com vários critérios | ❌ BUG de formato |
| 1340 | Eu Posso Adivinhar a Estrutura de Dados! | Pilha, fila e heap juntos | ✅ Correto |
| 1466 | Percurso em Árvore por Nível | ABP + BFS | ✅ Correto |

## Situação das outras 14 atividades

| Questão | Título | Assunto | Código do professor |
|---|---|---|---|
| 1022 | TDA Racional | Matemática (frações) | ✅ Correto |
| 1025 | Onde está o Mármore? | Ordenação + busca binária | ✅ Correto |
| 1068 | Balanço de Parênteses I | Pilha | ✅ Correto |
| 1069 | Diamantes e Areia | Pilha | ✅ Correto |
| 1083 | LEXSIM | Pilha (avaliador de expressões) | ⚠️ NÃO CONFERIDO: o arquivo não corresponde ao enunciado |
| 1088 | Bolhas e Baldes | Merge sort contando inversões | ❌ BUG: quebra ao rodar |
| 1110 | Jogando Cartas Fora | Fila (deque) | ⚠️ Correto nos exemplos (1 detalhe) |
| 1119 | The Dole Queue (fila circular) | Lista circular com 'ativos' | ❌ BUG de formato |
| 1162 | Organizador de Vagões | Contagem de trocas (insertion sort) | ✅ Correto |
| 1167 | Acampamento de Férias | Lista circular (Josefo) | ❌ BUG de lógica (quebra no exemplo) |
| 1211 | Lista Telefônica Econômica | Ordenação + prefixo comum | ✅ Correto |
| 1215 | Primeiro Dicionário de Andy | set + ordenação | ✅ Correto |
| 1259 | Pares e Ímpares | Ordenação | ✅ Correto |
| 1523 | Estacionamento Linear | Pilha | ❌ BUG de lógica |

## Qual estrutura usar

| Se o enunciado fala de... | Use | Em Python |
|---|---|---|
| último que entrou sai primeiro, parênteses, empilhar | Pilha | `list` com `append` e `pop()` |
| ordem de chegada, camadas, menor número de passos | Fila / BFS | `deque` com `append` e `popleft()` |
| o maior (ou menor) sai primeiro | Fila de prioridade | `heapq` (para o maior, use `-x`) |
| contar, agrupar, endereço por resto | Hash | `dict`, `x % m` |
| ordenar por mais de um critério | sort com tupla | `sort(key=lambda x: (a, b, c))` |
| explorar tudo, ilhas, componentes | DFS | recursão + `set` de visitados |
| árvore: inserir, buscar, percorrer | ABP | classe `No` com `esquerda`/`direita` |

**Como a entrada termina (confira sempre no enunciado):**

```python
# 1) Quantidade de casos na primeira linha (1076, 1077, 1082, 1194, 1195, 1236, 1244, 1256, 1466)
casos = int(input())
for caso in range(1, casos + 1):
    ...

# 2) Sentinela: para quando ler 0 (1023, 1063, 1087, 1112, 1258)
while True:
    n = int(input())
    if n == 0:
        break
    ...

# 3) Até o fim do arquivo (1100, 1200, 1242, 1251, 1340)
while True:
    try:
        linha = input()
    except EOFError:
        break
    ...
```

**Linha em branco:** leia com atenção se é "entre dois casos" ou "depois de cada caso, inclusive o último".

```python
# só ENTRE casos (1023, 1251, 1256, 1258)
if caso > 1:          # ou: if caso > 0, conforme o contador começa
    print()

# depois de TODO caso (1082, 1112, 1195, 1466)
print()
```

# Questões da prova

## Árvores

<a id="1194"></a>
### 1194 · Prefixa, Infixa e Posfixa

**Assunto:** Reconstruir árvore · **Código do professor:** ✅ Correto

**Ideia:** O 1º da prefixa é a raiz. Na infixa, o que fica à esquerda da raiz é a subárvore esquerda, e o que fica à direita é a direita. Repete em cada lado e anota a raiz por último (posfixa). O código guarda a posição de cada letra da infixa num `dict` para achar a raiz rápido.

**Pegadinhas:** Tudo vem numa linha só: `n, prefixa, infixa = input().split()`. Letras maiúsculas e minúsculas são diferentes.

```python
# 1194 - Prefixa, Infixa e Posfixa
# Assunto: reconstruir a árvore a partir de dois percursos.
# O 1º da prefixa é a raiz. Na infixa, o que fica à esquerda da raiz é a
# subárvore esquerda e o que fica à direita é a direita. Repetindo isso
# em cada lado e anotando a raiz por último, sai a posfixa.
def construir(pre, posicoes, inicio, fim, resultado, indice):
    # Trecho vazio da infixa: não há nó aqui
    if inicio > fim:
        return

    # O próximo da prefixa é a raiz deste trecho. indice é uma lista de um item
    # para que todas as chamadas recursivas avancem o mesmo contador.
    raiz = pre[indice[0]]
    indice[0] += 1

    # Posição da raiz na infixa: divide o trecho em esquerda e direita
    meio = posicoes[raiz]

    construir(pre, posicoes, inicio, meio - 1, resultado, indice)
    construir(pre, posicoes, meio + 1, fim, resultado, indice)

    # Posfixa: esquerda, direita e a raiz por ÚLTIMO
    resultado.append(raiz)


casos = int(input())

for _ in range(casos):
    # Tudo vem numa linha só: "6 ABCDEF CBAEDF"
    n, prefixa, infixa = input().split()

    n = int(n)

    # posicoes[letra] = índice da letra na infixa (acha a raiz sem precisar procurar)
    posicoes = {}

    for i in range(n):
        posicoes[infixa[i]] = i

    resultado = []

    construir(
        prefixa,
        posicoes,
        0,
        n - 1,
        resultado,
        [0]
    )

    print("".join(resultado))
```

<a id="1195"></a>
### 1195 · Árvore Binária de Busca

**Assunto:** ABP + 3 percursos · **Código do professor:** ✅ Correto

**Ideia:** Insere cada número (menor à esquerda, maior à direita) e imprime prefixa, infixa e posfixa. Os três percursos são a mesma recursão, só muda a linha do `append`: antes das chamadas (pré), no meio (in) ou depois (pós).

**Pegadinhas:** Rótulos exatos: `Pre.: `, `In..: `, `Post: `. Linha em branco depois de TODO caso, inclusive o último.

```python
# 1195 - Árvore Binária de Busca
# Assunto: ABP + percursos prefixo, infixo e posfixo.
# Inserção: menor vai para a esquerda, maior vai para a direita.
# Os três percursos são a mesma recursão; só muda a linha do append:
# antes das chamadas (pré), no meio (in) ou depois (pós).
#
# Cada nó guarda o valor e os dois filhos (None = sem filho).
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


def inserir(raiz, valor):
    # Achou um lugar vazio: o valor novo vira um nó aqui
    if raiz is None:
        return No(valor)

    # Menor desce pela esquerda; maior desce pela direita
    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    elif valor > raiz.valor:
        raiz.direita = inserir(raiz.direita, valor)

    return raiz


# Prefixa: raiz, esquerda, direita
def pre_ordem(raiz, resultado):
    if raiz is not None:
        resultado.append(str(raiz.valor))
        pre_ordem(raiz.esquerda, resultado)
        pre_ordem(raiz.direita, resultado)


# Infixa: esquerda, raiz, direita (numa ABP sai em ordem crescente)
def em_ordem(raiz, resultado):
    if raiz is not None:
        em_ordem(raiz.esquerda, resultado)
        resultado.append(str(raiz.valor))
        em_ordem(raiz.direita, resultado)


# Posfixa: esquerda, direita, raiz
def pos_ordem(raiz, resultado):
    if raiz is not None:
        pos_ordem(raiz.esquerda, resultado)
        pos_ordem(raiz.direita, resultado)
        resultado.append(str(raiz.valor))


casos = int(input())

for caso in range(1, casos + 1):
    n = int(input())
    valores = list(map(int, input().split()))

    # Começa com a árvore vazia e insere os valores na ordem da entrada
    raiz = None

    for valor in valores:
        raiz = inserir(raiz, valor)

    pre = []
    inf = []
    pos = []

    pre_ordem(raiz, pre)
    em_ordem(raiz, inf)
    pos_ordem(raiz, pos)

    print(f"Case {caso}:")
    # Rótulos exatos do enunciado: "Pre.: ", "In..: " e "Post: "
    print("Pre.: " + " ".join(pre))
    print("In..: " + " ".join(inf))
    print("Post: " + " ".join(pos))
    # Linha em branco depois de TODO caso, inclusive o último
    print()
```

<a id="1200"></a>
### 1200 · Operações em ABP I

**Assunto:** ABP com letras · **Código do professor:** ✅ Correto

**Ideia:** Lê comandos até o fim do arquivo: `I x` insere, `P x` busca, `INFIXA`/`PREFIXA`/`POSFIXA` imprimem. Uma função `percurso` com o tipo como parâmetro faz os três.

**Pegadinhas:** Fim por EOF: `try: input() except EOFError: break`. `I` não imprime nada. A saída é `x existe` ou `x nao existe` (sem acento).

```python
# 1200 - Operações em ABP I
# Assunto: ABP com letras.
# Comandos: "I x" insere, "P x" pesquisa e INFIXA, PREFIXA e POSFIXA
# imprimem a árvore. Lê até o fim do arquivo (EOF). As letras são
# comparadas pela ordem ASCII (maiúsculas vêm antes das minúsculas).
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None


def inserir(raiz, valor):
    if raiz is None:
        return No(valor)

    if valor < raiz.valor:
        raiz.esq = inserir(raiz.esq, valor)
    elif valor > raiz.valor:
        raiz.dir = inserir(raiz.dir, valor)

    return raiz


# Busca: compara com o nó e desce por um lado só, descartando o outro
def buscar(raiz, valor):
    if raiz is None:
        return False

    if raiz.valor == valor:
        return True

    if valor < raiz.valor:
        return buscar(raiz.esq, valor)

    return buscar(raiz.dir, valor)


# Um percurso só para os três tipos: muda o momento em que o nó entra
# no resultado (antes, entre ou depois das duas chamadas)
def percurso(raiz, tipo, resultado):
    if raiz is None:
        return

    if tipo == "PREFIXA":
        resultado.append(raiz.valor)

    percurso(raiz.esq, tipo, resultado)

    if tipo == "INFIXA":
        resultado.append(raiz.valor)

    percurso(raiz.dir, tipo, resultado)

    if tipo == "POSFIXA":
        resultado.append(raiz.valor)


raiz = None

while True:
    try:
        comando = input().split()
    except EOFError:
        break

    # comando[0] é o tipo; comando[1] é a letra (quando existe). "I" não imprime nada.
    if comando[0] == "I":
        raiz = inserir(raiz, comando[1])

    elif comando[0] == "P":
        if buscar(raiz, comando[1]):
            print(comando[1], "existe")
        else:
            # Saída sem acento, como no enunciado
            print(comando[1], "nao existe")

    # Os outros comandos são INFIXA, PREFIXA ou POSFIXA
    else:
        resultado = []
        percurso(raiz, comando[0], resultado)
        print(" ".join(resultado))
```

<a id="1466"></a>
### 1466 · Percurso em Árvore por Nível

**Assunto:** ABP + BFS · **Código do professor:** ✅ Correto

**Ideia:** Monta a ABP e percorre por nível com uma FILA (`deque`): tira da frente com `popleft()` e coloca os filhos no fim.

**Pegadinhas:** `Case n:` e linha em branco depois de todo caso. Fila é `deque`, não `list.pop(0)`.

```python
# 1466 - Percurso em Árvore por Nível
# Assunto: ABP + BFS (busca em largura).
# Monta a ABP e imprime os nós nível por nível, da esquerda para a direita.
#
# deque é uma fila: append() coloca no fim e popleft() tira da frente.
from collections import deque

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


def inserir(raiz, valor):
    if raiz is None:
        return No(valor)

    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    else:
        raiz.direita = inserir(raiz.direita, valor)

    return raiz


# A fila começa com a raiz. Cada nó atendido manda os filhos para o fim
# da fila, então um nível inteiro sai antes do próximo.
def percurso_nivel(raiz):
    fila = deque()
    fila.append(raiz)

    resultado = []

    while fila:
        # Atende quem está na frente da fila
        atual = fila.popleft()

        resultado.append(str(atual.valor))

        if atual.esquerda is not None:
            fila.append(atual.esquerda)

        if atual.direita is not None:
            fila.append(atual.direita)

    return resultado


casos = int(input())

for caso in range(1, casos + 1):
    n = int(input())
    valores = list(map(int, input().split()))

    raiz = None

    for valor in valores:
        raiz = inserir(raiz, valor)

    resultado = percurso_nivel(raiz)

    print(f"Case {caso}:")
    print(" ".join(resultado))
    # Linha em branco depois de TODO caso, inclusive o último
    print()
```

## Grafos

<a id="1076"></a>
### 1076 · Desenhando Labirintos

**Assunto:** Grafo sem ciclo · **Código do professor:** ✅ Correto

**Ideia:** Sem ciclo, o desenho é uma árvore: para voltar ao início, a caneta passa 2 vezes em cada traço. Resposta = 2 × número de arestas DIFERENTES.

**Pegadinhas:** `1 4` e `4 1` são a mesma aresta: o código guarda `tuple(sorted((x, y)))` num `set`. A linha `V A` é lida mas o V não é usado.

```python
# 1076 - Desenhando Labirintos
# Assunto: grafo sem ciclo (árvore).
# Sem ciclo, para desenhar tudo e voltar ao início sem levantar a caneta,
# cada traço é feito 2 vezes (ida e volta). Resposta = 2 x número de
# arestas DIFERENTES.
casos = int(input())

for _ in range(casos):
    inicio = int(input())

    # v (vértices) é lido mas não é usado; a = quantidade de arestas
    v, a = map(int, input().split())

    # set guarda cada aresta uma vez só
    arestas = set()

    for _ in range(a):
        x, y = map(int, input().split())

        # sorted deixa "1 4" e "4 1" iguais: (1, 4). Assim a aresta repetida
        # não é contada duas vezes.
        aresta = tuple(sorted((x, y)))
        arestas.add(aresta)

    movimentos = len(arestas) * 2

    print(movimentos)
```

<a id="1082"></a>
### 1082 · Componentes Conexos

**Assunto:** DFS · **Código do professor:** ✅ Correto

**Ideia:** Para cada vértice ainda não visitado (em ordem alfabética), roda uma DFS: tudo o que ela alcança é um componente. Cada componente sai ordenado.

**Pegadinhas:** Cada componente termina com vírgula (`a,c,`). Depois vem `N connected components` e uma linha em branco em todo caso. Vértice sem aresta também é componente.

```python
# 1082 - Componentes Conexos
# Assunto: grafo + DFS (busca em profundidade).
# Cada DFS iniciada num vértice ainda não visitado descobre um componente
# (uma "ilha"). Os vértices de cada componente saem em ordem alfabética.
def dfs(grafo, vertice, visitados, componente):
    # Marca como visitado para não passar de novo (o grafo pode ter ciclo)
    visitados.add(vertice)
    componente.append(vertice)

    # Vai fundo em cada vizinho ainda não visitado (a recursão faz o papel da pilha)
    for vizinho in grafo[vertice]:
        if vizinho not in visitados:
            dfs(grafo, vizinho, visitados, componente)


casos = int(input())

for caso in range(1, casos + 1):
    v, e = map(int, input().split())

    # Lista de adjacência: grafo['a'] = lista de vizinhos de 'a'
    grafo = {}

    # Os vértices são as v primeiras letras: chr(ord('a') + i) dá 'a', 'b', 'c'...
    for i in range(v):
        letra = chr(ord('a') + i)
        grafo[letra] = []

    for _ in range(e):
        a, b = input().split()

        # Grafo não direcionado: a aresta vale nos dois sentidos
        grafo[a].append(b)
        grafo[b].append(a)

    visitados = set()
    componentes = []

    # Percorre os vértices em ordem; cada um ainda não visitado começa uma
    # DFS nova, ou seja, um componente novo
    for vertice in sorted(grafo):
        if vertice not in visitados:
            componente = []

            dfs(grafo, vertice, visitados, componente)

            componente.sort()
            componentes.append(componente)

    print(f"Case #{caso}:")

    for componente in componentes:
        # Cada componente termina com vírgula: "a,c,"
        print(",".join(componente) + ",")

    print(f"{len(componentes)} connected components")
    # Linha em branco depois de TODO caso, inclusive o último
    print()
```

<a id="1100"></a>
### 1100 · Movimentos do Cavalo

**Assunto:** BFS em grade · **Código do professor:** ❌ NÃO EXISTE no repositório (usar o desta cola)

**Ideia:** As 64 casas são vértices e cada pulo em L é uma aresta. BFS a partir da origem: a primeira vez que chega no destino é o menor número de pulos.

**Pegadinhas:** Converter `e2` em `(4, 1)`: `ord(letra) - ord('a')` e `int(numero) - 1`. Origem igual ao destino dá 0. Lê até EOF.

```python
# 1100 - Movimentos do Cavalo (não existe no repositório do professor)
# Ideia: BFS (busca em largura). As 64 casas são os vértices e cada pulo
# em "L" é uma aresta. Como todo pulo custa 1, a primeira vez que a BFS
# chega no destino é pelo menor número de pulos (ela anda em "ondas").
#
# deque é uma fila: append() coloca no fim e popleft() tira da frente.
from collections import deque

# As 8 jogadas possíveis do cavalo: quanto ele anda em (coluna, linha)
pulos = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def bfs(origem, destino):
    distancia = {origem: 0}          # serve também como "visitados"
    fila = deque([origem])

    while fila:
        casa = fila.popleft()        # atende quem está na frente da fila

        if casa == destino:
            return distancia[casa]

        coluna, linha = casa

        for dc, dl in pulos:
            nova = (coluna + dc, linha + dl)

            # Só vale se a casa nova estiver dentro do tabuleiro 8x8
            dentro = 0 <= nova[0] < 8 and 0 <= nova[1] < 8

            if dentro and nova not in distancia:
                distancia[nova] = distancia[casa] + 1
                fila.append(nova)

    return -1


while True:
    try:
        linha = input()
    except EOFError:
        break

    # Pula linhas em branco
    if not linha.strip():
        continue

    a, b = linha.split()

    # "e2" vira (4, 1): letra -> coluna 0..7, número -> linha 0..7
    origem = (ord(a[0]) - ord('a'), int(a[1]) - 1)
    destino = (ord(b[0]) - ord('a'), int(b[1]) - 1)

    print(f"To get from {a} to {b} takes {bfs(origem, destino)} knight moves.")
```

## Pilha

<a id="1063"></a>
### 1063 · Trilhos Novamente... Traçando Movimentos

**Assunto:** Pilha (estação de trem) · **Código do professor:** ❌ BUG de formato

**Ideia:** Empilha os vagões que chegam (I) e desempilha (R) sempre que o topo é o próximo vagão desejado. Se acabou a entrada e o topo não serve, é impossível.

**Pegadinhas:** Os movimentos saem GRUDADOS (`IIIRIRRR`), e o professor usa `" ".join`. No impossível, imprime os movimentos feitos e depois ` Impossible` (com espaço antes).

```python
# 1063 - Trilhos Novamente... Traçando Movimentos
# Assunto: pilha (a estação funciona como uma pilha).
# I = vagão entra na estação (empilha); R = vagão sai (desempilha).
# Os movimentos saem grudados (IIIRIRRR); se não der, imprime o que
# foi feito seguido de " Impossible". Para quando ler 0.
while True:
    n = int(input())
    if n == 0:
        break
    # split() separa as letras: "e t d a" vira ['e', 't', 'd', 'a']
    entrada = input().split()
    saida = input().split()
    pilha = []
    movimentos = []
    pos_entrada = 0
    pos_saida = 0

    # pos_saida = próximo vagão que precisa sair, na ordem pedida
    while pos_saida < n:

        # 1) Se ainda tem vagão chegando, ele entra na estação
        if pos_entrada < n:
            pilha.append(entrada[pos_entrada])
            movimentos.append("I")
            pos_entrada += 1

        # 2) Enquanto o topo da pilha for o próximo vagão pedido, ele sai
        while (
            pilha
            and pos_saida < n
            and pilha[-1] == saida[pos_saida]
        ):
            pilha.pop()
            movimentos.append("R")
            pos_saida += 1

        # 3) Todos já entraram e o topo não é o vagão pedido: impossível
        if pos_entrada == n:
            if pos_saida < n and (
                not pilha or pilha[-1] != saida[pos_saida]
            ):
                break
    # CORREÇÃO: os movimentos saem grudados (IIIRIRRR) e, quando não der,
    # imprime o que já foi feito seguido de " Impossible".
    if pos_saida == n:
        print("".join(movimentos))
    else:
        print("".join(movimentos) + " Impossible")
```

<a id="1077"></a>
### 1077 · Infixa para Posfixa

**Assunto:** Pilha de operadores · **Código do professor:** ✅ Correto

**Ideia:** Letra ou número vai direto para a saída. `(` empilha. `)` desempilha até achar o `(`. Operador: desempilha enquanto o topo tiver prioridade maior ou igual, depois empilha. No fim, esvazia a pilha.

**Pegadinhas:** Prioridades: `^` = 3, `*` `/` = 2, `+` `-` = 1. A função `prioridade` devolve 0 para `(`.

```python
# 1077 - Infixa para Posfixa
# Assunto: pilha de operadores.
# Letras e números vão direto para a saída. Os operadores esperam na pilha
# e saem quando chega um de prioridade menor ou igual, ou no fim.
# Exemplo: (A*2+c-d)/2 vira A2*c+d-2/
def prioridade(operador):

    # Quanto maior o número, maior a prioridade. "(" cai no return 0.
    if operador == "^":
        return 3

    if operador == "*" or operador == "/":
        return 2

    if operador == "+" or operador == "-":
        return 1

    return 0


n = int(input())

for _ in range(n):

    expressao = input().strip()

    pilha = []
    saida = []

    for caractere in expressao:

        # Operandos
        # isalnum() é True para letra ou número
        if caractere.isalnum():

            saida.append(caractere)

        # Abre parênteses
        elif caractere == "(":

            pilha.append(caractere)

        # Fecha parênteses
        elif caractere == ")":

            # Desempilha tudo até achar o "(" correspondente
            while pilha and pilha[-1] != "(":

                saida.append(pilha.pop())

            # Descarta o próprio "(" (ele não vai para a saída)
            if pilha:
                pilha.pop()

        # Operadores
        else:

            # Antes de empilhar, tira da pilha os operadores de prioridade maior ou
            # igual (eles precisam ser calculados antes)
            while (
                pilha
                and pilha[-1] != "("
                and prioridade(pilha[-1]) >= prioridade(caractere)
            ):

                saida.append(pilha.pop())

            pilha.append(caractere)

    # Esvazia a pilha
    while pilha:

        saida.append(pilha.pop())

    # join junta a lista numa string só, sem separador
    print("".join(saida))
```

<a id="1242"></a>
### 1242 · Ácido Ribonucleico Alienígena

**Assunto:** Pilha (pares que se anulam) · **Código do professor:** ❌ BUG de lógica (algoritmo errado)

**Ideia:** Funciona como conferir parênteses: percorre a fita; se a base nova liga com a do topo (B-S ou C-F), as duas somem e conta 1; senão, empilha.

**Pegadinhas:** O professor usa programação dinâmica e, para `SFBC`, liga S com B pulando o F: dá 1, mas o certo é 0. Lê até EOF.

```python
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
```

## Fila e fila de prioridade

<a id="1340"></a>
### 1340 · Eu Posso Adivinhar a Estrutura de Dados!

**Assunto:** Pilha, fila e heap juntos · **Código do professor:** ✅ Correto

**Ideia:** Simula as três estruturas ao mesmo tempo e elimina a que devolver um valor diferente. `heapq` é de MÍNIMO: insere `-x` e nega de novo ao tirar.

**Pegadinhas:** Remover de estrutura vazia elimina ela. Ordem dos testes: 0 sobrando = `impossible`, mais de 1 = `not sure`. Lê até EOF.

```python
# 1340 - Eu Posso Adivinhar a Estrutura de Dados!
# Assunto: pilha, fila e fila de prioridade ao mesmo tempo.
# Simula as três estruturas com as mesmas operações e elimina a que
# devolver um valor diferente do esperado. Lê até o fim do arquivo (EOF).
#
# heapq é um heap de MÍNIMO (heappop tira o menor). Para tirar o MAIOR
# primeiro, guardamos -valor e negamos de novo ao tirar.
from collections import deque
import heapq

while True:

    try:
        n = int(input())
    except EOFError:
        break

    pilha = []
    fila = deque()
    prioridade = []

    # Começa achando que pode ser qualquer uma das três
    eh_pilha = True
    eh_fila = True
    eh_prioridade = True

    for _ in range(n):

        operacao, valor = map(int, input().split())

        if operacao == 1:

            # Inserção
            pilha.append(valor)
            fila.append(valor)
            heapq.heappush(prioridade, -valor)

        else:

            # Verificar PILHA
            # Remover de uma estrutura vazia já elimina ela
            if not pilha:
                eh_pilha = False
            else:
                # Pilha: sai o ÚLTIMO que entrou
                removido = pilha.pop()

                if removido != valor:
                    eh_pilha = False

            # Verificar FILA
            if not fila:
                eh_fila = False
            else:
                # Fila: sai o PRIMEIRO que entrou
                removido = fila.popleft()

                if removido != valor:
                    eh_fila = False

            # Verificar FILA DE PRIORIDADE
            if not prioridade:
                eh_prioridade = False
            else:
                # Fila de prioridade: sai o MAIOR (o sinal de menos desfaz o -valor)
                removido = -heapq.heappop(prioridade)

                if removido != valor:
                    eh_prioridade = False

    # True vale 1 e False vale 0: a soma diz quantas estruturas ainda são possíveis
    possibilidades = sum([
        eh_pilha,
        eh_fila,
        eh_prioridade
    ])

    if possibilidades == 0:
        print("impossible")

    elif possibilidades > 1:
        print("not sure")

    elif eh_pilha:
        print("stack")

    elif eh_fila:
        print("queue")

    else:
        print("priority queue")
```

## Ordenação

<a id="1244"></a>
### 1244 · Ordenação por Tamanho

**Assunto:** sort estável · **Código do professor:** ✅ Correto

**Ideia:** `sort(key=len, reverse=True)`: do maior para o menor tamanho. O sort do Python é estável, então palavras do mesmo tamanho ficam na ordem original.

**Pegadinhas:** Não precisa de desempate manual: a estabilidade do sort já mantém a ordem original. `key=lambda p: -len(p)` daria o mesmo resultado.

```python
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
```

<a id="1251"></a>
### 1251 · Diga-me a Frequência

**Assunto:** dict + sort com tupla · **Código do professor:** ❌ BUG: quebra ao rodar

**Ideia:** Conta cada caractere com `ord` num `dict` e ordena por `(frequencia, -codigo)`: menor frequência primeiro; no empate, maior código ASCII primeiro.

**Pegadinhas:** A entrada NÃO tem a quantidade de casos: vai até o fim do arquivo. O professor faz `int(input())` e quebra na primeira linha (`AAABBC`). Linha em branco só ENTRE os blocos.

```python
# 1251 - Diga-me a Frequência
# Assunto: dicionário (dict) + ordenação com tupla.
# Conta quantas vezes cada caractere aparece e imprime "código ASCII" e
# "frequência": menor frequência primeiro; no empate, maior código primeiro.
#
# CORREÇÃO: a entrada NÃO tem a quantidade de casos; vai até o fim do arquivo (EOF).
caso = 0

while True:

    try:
        texto = input()
    except EOFError:
        break

    # Linha em branco ENTRE dois conjuntos de saída
    if caso > 0:
        print()
    caso += 1

    frequencia = {}

    for caractere in texto:

        # ord('A') = 65: o código ASCII do caractere
        codigo = ord(caractere)

        if codigo not in frequencia:
            frequencia[codigo] = 0

        frequencia[codigo] += 1

    caracteres = list(frequencia.keys())

    # A chave é uma tupla: ordena pela frequência e, no empate, por -codigo
    # (o sinal de menos inverte a ordem: maior código primeiro)
    caracteres.sort(
        key=lambda codigo: (frequencia[codigo], -codigo)
    )

    for codigo in caracteres:

        print(codigo, frequencia[codigo])
```

<a id="1258"></a>
### 1258 · Camisetas

**Assunto:** sort com vários critérios · **Código do professor:** ❌ BUG de formato

**Ideia:** Ordena por `(cor, tamanho, nome)`, com o tamanho convertido por `{"P": 0, "M": 1, "G": 2}` para sair P, M, G.

**Pegadinhas:** Linha em branco só ENTRE dois casos. O professor imprime também depois do último.

```python
# 1258 - Camisetas
# Assunto: ordenação com vários critérios.
# Ordena por cor, depois por tamanho (P, M, G) e depois por nome.
caso = 0

while True:

    n = int(input())

    if n == 0:
        break

    # CORREÇÃO: linha em branco só ENTRE dois casos, não depois do último
    if caso > 0:
        print()
    caso += 1

    camisetas = []

    for _ in range(n):

        nome = input()
        cor, tamanho = input().split()

        camisetas.append((cor, tamanho, nome))

    # A chave é uma tupla (cor, tamanho, nome): compara a cor; no empate, o
    # tamanho; no empate, o nome. O dict troca P, M, G por 0, 1, 2 para o
    # tamanho sair nessa ordem.
    camisetas.sort(
        key=lambda x: (
            x[0],
            {"P": 0, "M": 1, "G": 2}[x[1]],
            x[2]
        )
    )

    for cor, tamanho, nome in camisetas:

        print(cor, tamanho, nome)
```

## Tabela hash

<a id="1256"></a>
### 1256 · Tabelas Hash

**Assunto:** Hash com encadeamento · **Código do professor:** ❌ BUG de formato

**Ideia:** Cada posição da tabela é uma lista. A chave vai para `valor % m` e entra no fim da lista dessa posição.

**Pegadinhas:** Toda linha termina com ` \` (espaço e barra). Em Python, a barra se escreve `"\\"`. O professor não imprime a barra. Linha em branco só ENTRE casos.

```python
# 1256 - Tabelas Hash
# Assunto: tabela hash com encadeamento.
# Cada chave vai para a posição chave % m (resto da divisão) e entra no
# fim da lista daquela posição. Cada linha da saída fica assim:
# "2 -> 2 -> 51 -> 86 -> \" (a posição, as chaves e uma barra no fim).
casos = int(input())

for caso in range(casos):

    m, c = map(int, input().split())

    # Uma lista vazia para cada posição. Não use [[]] * m: as m posições
    # seriam a MESMA lista.
    tabela = [[] for _ in range(m)]

    valores = list(map(int, input().split()))

    for valor in valores:

        # Função de hash: o resto da divisão por m
        posicao = valor % m

        tabela[posicao].append(valor)

    for i in range(m):

        # end="" não pula linha: o resto vai sendo impresso na mesma linha
        print(f"{i} ->", end="")

        for valor in tabela[i]:

            print(f" {valor} ->", end="")

        # CORREÇÃO: toda linha termina com " \" (o "\\" no Python imprime uma barra só)
        print(" \\")

    # Linha em branco só ENTRE dois casos
    if caso < casos - 1:
        print()
```

<a id="1023"></a>
### 1023 · Estiagem

**Assunto:** dict + ordenação · **Código do professor:** ❌ BUG: arredondamento e linha em branco

**Ideia:** Agrupa por consumo por pessoa (`quantidade // pessoas`) somando os moradores num `dict`, ordena pelas chaves e calcula a média geral.

**Pegadinhas:** A média tem 2 casas SEM arredondar (truncada): `math.floor(media * 100) / 100`. Com `:.2f` direto, 13.2857 vira 13.29 e o certo é 13.28. Linha em branco só ENTRE casos, nunca no fim.

```python
# 1023 - Estiagem
# Assunto: dicionário (dict) + ordenação.
# Para cada cidade, agrupa os moradores pelo consumo por pessoa e calcula
# o consumo médio geral com 2 casas TRUNCADAS (sem arredondar).
#
# math.floor arredonda para baixo: math.floor(1328.57) = 1328.
import math

caso = 1

while True:

    n = int(input())

    if n == 0:
        break

    # CORREÇÃO: linha em branco só ENTRE dois casos (o enunciado proíbe no fim)
    if caso > 1:
        print()

    # consumo[consumo por pessoa] = quantos moradores consomem esse valor
    consumo = {}

    total_pessoas = 0
    total_consumo = 0

    for _ in range(n):

        pessoas, quantidade = map(int, input().split())

        total_pessoas += pessoas
        total_consumo += quantidade

        # "//" é a divisão inteira: o consumo por pessoa arredondado para baixo
        consumo_por_pessoa = quantidade // pessoas

        # dict.get(chave, 0) devolve o valor da chave, ou 0 se ela ainda não existe
        consumo[consumo_por_pessoa] = consumo.get(
            consumo_por_pessoa, 0
        ) + pessoas

    # items() devolve os pares (consumo, moradores); sorted ordena pelo consumo
    valores = sorted(consumo.items())

    print(f"Cidade# {caso}:")

    resultado = []

    for consumo_medio, pessoas in valores:
        resultado.append(
            f"{pessoas}-{consumo_medio}"
        )

    print(" ".join(resultado))

    # CORREÇÃO: o enunciado pede 2 casas SEM arredondar, ou seja, truncar.
    # Só com {media:.2f}, 186/14 = 13.2857 viraria 13.29 (o certo é 13.28).
    media = math.floor(total_consumo / total_pessoas * 100) / 100

    # :.2f formata com 2 casas decimais
    print(f"Consumo medio: {media:.2f} m3.")

    caso += 1
```

## Strings

<a id="1236"></a>
### 1236 · Compactação de texto

**Assunto:** Varredura de sequências · **Código do professor:** ⚠️ Correto nos exemplos (1 detalhe)

**Ideia:** Varre a linha contando sequências de `0` ou de espaços. Com 3 ou mais, troca por `#` (zeros) ou `$` (espaços) seguido de `chr(quantidade)`. Acima de 255, quebra em blocos de 255.

**Pegadinhas:** Com 1 ou 2, mantém como está. Detalhe: com 128 a 255 repetições, `chr()` vira caractere fora do ASCII, e o Python imprime em UTF-8 (2 bytes). A linha `sys.stdout.reconfigure(encoding="latin-1")` resolve. Os exemplos do enunciado não pegam isso.

```python
# 1236 - Compactação de texto
# Assunto: varredura de sequências numa string.
# Três ou mais zeros seguidos viram "#" + chr(quantidade); três ou mais
# espaços viram "$" + chr(quantidade). Uma ou duas repetições ficam como
# estão. chr(número) devolve o caractere daquele código: chr(35) = "#".
import sys

# CORREÇÃO: com 128 a 255 repetições, chr(quantidade) vira um caractere fora do
# ASCII. Sem esta linha, o Python o imprime em UTF-8 (2 bytes) e a saída não bate
# com a esperada, que tem 1 byte por caractere. Os exemplos do enunciado não pegam
# isso porque as contagens deles são pequenas (35, 38 e 44).
sys.stdout.reconfigure(encoding="latin-1")

n = int(input())

for _ in range(n):

    texto = input()

    resultado = []
    i = 0

    # i anda pela linha; cada bloco abaixo consome uma sequência inteira
    while i < len(texto):

        # Contagem de zeros consecutivos
        if texto[i] == '0':

            inicio = i

            while i < len(texto) and texto[i] == '0':
                i += 1

            quantidade = i - inicio

            # Só compacta se houver pelo menos 3
            if quantidade >= 3:

                # Um caractere só guarda até 255: sequências maiores viram vários blocos
                while quantidade > 255:

                    resultado.append('#')
                    resultado.append(chr(255))

                    quantidade -= 255

                resultado.append('#')
                resultado.append(chr(quantidade))

            else:

                resultado.append('0' * quantidade)

        # Contagem de espaços consecutivos
        elif texto[i] == ' ':

            inicio = i

            while i < len(texto) and texto[i] == ' ':
                i += 1

            quantidade = i - inicio

            # Só compacta se houver pelo menos 3
            if quantidade >= 3:

                while quantidade > 255:

                    resultado.append('$')
                    resultado.append(chr(255))

                    quantidade -= 255

                resultado.append('$')
                resultado.append(chr(quantidade))

            else:

                resultado.append(' ' * quantidade)

        # Qualquer outro caractere
        else:

            resultado.append(texto[i])
            i += 1

    print(''.join(resultado))
```

## Matemática

<a id="1087"></a>
### 1087 · Dama

**Assunto:** Casos fixos · **Código do professor:** ✅ Correto

**Ideia:** A dama chega em 0 movimentos (mesma casa), 1 (mesma linha, mesma coluna ou mesma diagonal, isto é, `abs(x1-x2) == abs(y1-y2)`) ou 2 (qualquer outro caso).

**Pegadinhas:** Para quando vier `0 0 0 0`.

```python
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
```

## Árvore de Fenwick (BIT)

<a id="1112"></a>
### 1112 · Schweisen

**Assunto:** BIT 2D (soma em retângulo) · **Código do professor:** ❌ BUG de lógica

**Ideia:** A BIT 2D soma retângulos rápido: `consultar(x, y)` soma de (0,0) até (x,y), e o retângulo sai por inclusão-exclusão das quatro somas. `x & -x` é o pulo de cada posição.

**Pegadinhas:** Os cantos do retângulo podem vir em qualquer ordem (o exemplo tem `P 0 1 1 0`): use `min` e `max` antes de consultar. O professor não faz isso e o exemplo dá 0 em vez de 270. As coordenadas começam em 0 e a BIT em 1, daí o `+1`. Linha em branco depois de todo caso.

```python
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
```

# Outras atividades do repositório (fora da prova)

<a id="1022"></a>
### 1022 · TDA Racional

**Assunto:** Matemática (frações) · **Código do professor:** ✅ Correto

**Ideia:** Aplica a fórmula da operação, guarda o resultado sem simplificar e depois divide numerador e denominador pelo `gcd` (máximo divisor comum).

**Pegadinhas:** A saída mostra as duas frações: `10/8 = 5/4`. A leitura separa os 7 pedaços: `n1, _, d1, operador, n2, _, d2 = input().split()`.

```python
# 1022 - TDA Racional
# Assunto: frações.
# Para cada linha "N1 / D1 op N2 / D2", imprime o resultado sem simplificar
# e depois simplificado: "10/8 = 5/4".
#
# gcd = máximo divisor comum (biblioteca math). Exemplo: gcd(10, 8) = 2.
from math import gcd

n = int(input())

for _ in range(n):

    # split() separa pelos espaços: "1 / 2 + 3 / 4" vira 7 pedaços.
    # Os "_" guardam as barras "/", que não são usadas.
    n1, _, d1, operador, n2, _, d2 = input().split()

    n1 = int(n1)
    d1 = int(d1)
    n2 = int(n2)
    d2 = int(d2)

    # Fórmulas de frações. Exemplo: a/b + c/d = (a*d + c*b) / (b*d)
    if operador == "+":
        numerador = n1 * d2 + n2 * d1
        denominador = d1 * d2

    elif operador == "-":
        numerador = n1 * d2 - n2 * d1
        denominador = d1 * d2

    elif operador == "*":
        numerador = n1 * n2
        denominador = d1 * d2

    else:  # divisão
        numerador = n1 * d2
        denominador = d1 * n2

    # Guarda o resultado original
    original_numerador = numerador
    original_denominador = denominador

    # Simplificação
    divisor = gcd(
        abs(numerador),
        abs(denominador)
    )

    # Divide os dois pelo MDC ("//" é a divisão inteira)
    numerador //= divisor
    denominador //= divisor

    # Mantém o sinal no numerador
    if denominador < 0:
        numerador *= -1
        denominador *= -1

    print(
        f"{original_numerador}/{original_denominador} = "
        f"{numerador}/{denominador}"
    )
```

<a id="1025"></a>
### 1025 · Onde está o Mármore?

**Assunto:** Ordenação + busca binária · **Código do professor:** ✅ Correto

**Ideia:** Ordena os mármores e usa `bisect_left`, que devolve a PRIMEIRA posição onde o número poderia entrar.

**Pegadinhas:** Confira `pos < n and marmores[pos] == numero` (o `bisect` devolve posição mesmo se o número não existir). A posição impressa é `pos + 1`.

```python
# 1025 - Onde está o Mármore?
# Assunto: ordenação + busca binária.
# Ordena os mármores e, para cada consulta, diz em que posição (contando
# a partir de 1) está a PRIMEIRA ocorrência do número.
#
# bisect_left(lista, x) faz busca binária numa lista ORDENADA e devolve a
# primeira posição onde x poderia entrar sem quebrar a ordem.
from bisect import bisect_left

caso = 1

# Lê casos até aparecer "0 0"
while True:
    n, q = map(int, input().split())

    if n == 0 and q == 0:
        break

    marmores = []

    for _ in range(n):
        marmores.append(int(input()))

    # A busca binária só funciona com a lista ordenada
    marmores.sort()

    print(f"CASE# {caso}:")

    for _ in range(q):
        numero = int(input())

        pos = bisect_left(marmores, numero)

        # pos < n evita erro quando o número é maior que todos (bisect devolve n).
        # marmores[pos] == numero confirma que o número existe de verdade.
        if pos < n and marmores[pos] == numero:
            # +1 porque o enunciado conta as posições a partir de 1
            print(f"{numero} found at {pos+1}")
        else:
            print(f"{numero} not found")

    caso += 1
```

<a id="1068"></a>
### 1068 · Balanço de Parênteses I

**Assunto:** Pilha · **Código do professor:** ✅ Correto

**Ideia:** Empilha cada `(` e desempilha a cada `)`. Se aparecer `)` com a pilha vazia, ou se sobrar algo no fim, está incorreto.

**Pegadinhas:** Lê até o fim do arquivo (EOF). Só os parênteses importam; o resto da expressão é ignorado.

```python
# 1068 - Balanço de Parênteses I
# Assunto: pilha.
# Cada "(" é empilhado e cada ")" desempilha o seu par. Está correta se
# nenhum ")" aparecer com a pilha vazia e se não sobrar nada no fim.
# Lê até o fim do arquivo (EOF).
while True:
    try:
        expressao = input()

        pilha = []
        correta = True

        for caractere in expressao:

            # Abre parêntese: empilha
            if caractere == '(':
                pilha.append(caractere)

            elif caractere == ')':

                # Fechou sem ter aberto: já está incorreta
                if len(pilha) == 0:
                    correta = False
                    break

                pilha.pop()

        # Se sobrou "(" na pilha, algum parêntese foi aberto e nunca fechado
        if correta and len(pilha) == 0:
            print("correct")
        else:
            print("incorrect")

    # input() lança EOFError quando a entrada acaba
    except EOFError:
        break
```

<a id="1069"></a>
### 1069 · Diamantes e Areia

**Assunto:** Pilha · **Código do professor:** ✅ Correto

**Ideia:** Empilha cada `<`; cada `>` que encontra um `<` na pilha forma um diamante. A areia (`.`) é ignorada.

**Pegadinhas:** Um `>` com a pilha vazia não faz nada.

```python
# 1069 - Diamantes e Areia
# Assunto: pilha.
# Cada "<" é empilhado; cada ">" que encontra um "<" na pilha forma
# um diamante. A areia (".") é ignorada.
n = int(input())

for _ in range(n):

    linha = input()

    pilha = []
    diamantes = 0

    for caractere in linha:

        if caractere == '<':
            pilha.append('<')

        elif caractere == '>':

            # Só forma diamante se houver um "<" esperando na pilha
            if pilha:
                pilha.pop()
                diamantes += 1

    print(diamantes)
```

<a id="1083"></a>
### 1083 · LEXSIM

**Assunto:** Pilha (avaliador de expressões) · **Código do professor:** ⚠️ NÃO CONFERIDO: o arquivo não corresponde ao enunciado

**Ideia:** O 1083 do beecrowd converte expressões para posfixa e acusa `Lexical Error!` ou `Syntax Error!`. O arquivo do professor resolve outro problema (transferências entre reservas de bancos).

**Pegadinhas:** O repositório não tem o enunciado (.png) desta atividade. O código foi mantido como está, com um aviso no topo. Pergunte ao professor qual é o enunciado certo.

```python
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
```

<a id="1088"></a>
### 1088 · Bolhas e Baldes

**Assunto:** Merge sort contando inversões · **Código do professor:** ❌ BUG: quebra ao rodar

**Ideia:** Cada jogada desfaz uma inversão. Quem ganha depende só da PARIDADE do número de inversões: ímpar, Marcelo; par, Carlos. O merge sort conta as inversões em O(n log n).

**Pegadinhas:** O N e a sequência vêm na MESMA linha (`5 1 5 3 4 2`). O professor lia o N sozinho e quebrava.

```python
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
```

<a id="1110"></a>
### 1110 · Jogando Cartas Fora

**Assunto:** Fila (deque) · **Código do professor:** ⚠️ Correto nos exemplos (1 detalhe)

**Ideia:** Enquanto houver 2 ou mais cartas: descarta a do topo (`popleft`) e manda a seguinte para o fim (`append(popleft())`).

**Pegadinhas:** Com n = 1 não há descarte, e a linha deve ser `Discarded cards:` sem espaço no fim. O `print` com vírgula do professor deixava o espaço.

```python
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
```

<a id="1119"></a>
### 1119 · The Dole Queue (fila circular)

**Assunto:** Lista circular com 'ativos' · **Código do professor:** ❌ BUG de formato

**Ideia:** Um vetor `ativas` marca quem ainda está no círculo. Um contador anda k no sentido horário e o outro anda m no anti-horário, pulando quem já saiu.

**Pegadinhas:** Cada número ocupa 3 posições (`f"{x:3d}"`) e o par sai junto, sem vírgula entre os dois: `  4  8,  9  5`. O professor imprimia `4,8,9,5`.

```python
# 1119 - The Dole Queue (fila circular)
# Assunto: lista circular com um vetor de "ativos".
# Um contador anda k pessoas no sentido horário e o outro anda m no
# anti-horário, pulando quem já saiu. Cada rodada tira as pessoas
# escolhidas; se os dois escolherem a mesma, ela sai sozinha.
while True:

    n, k, m = map(int, input().split())

    if n == 0 and k == 0 and m == 0:
        break

    pessoas = list(range(1, n + 1))

    # True = pessoa ainda está na fila
    ativas = [True] * n

    pos_k = 0
    pos_m = n - 1

    quantidade = 0
    resultado = []

    while quantidade < n:

        # Contagem K no sentido horário
        contador = k

        # Conta k pessoas ATIVAS a partir de pos_k (quem já saiu não conta).
        # O % n faz a contagem dar a volta no círculo.
        while contador > 0:

            if ativas[pos_k]:
                contador -= 1

            if contador > 0:
                pos_k = (pos_k + 1) % n

        pessoa_k = pessoas[pos_k]

        # Contagem M no sentido anti-horário
        contador = m

        while contador > 0:

            if ativas[pos_m]:
                contador -= 1

            if contador > 0:
                pos_m = (pos_m - 1) % n

        pessoa_m = pessoas[pos_m]

        # As duas contagens encontraram a mesma pessoa
        if pessoa_k == pessoa_m:

            # CORREÇÃO: cada número ocupa 3 posições ("%3d")
            resultado.append(f"{pessoa_k:3d}")

            ativas[pos_k] = False

            quantidade += 1

        # Encontraram pessoas diferentes
        else:

            # CORREÇÃO: o par sai junto, sem vírgula entre os dois ("  4  8")
            resultado.append(f"{pessoa_k:3d}{pessoa_m:3d}")

            ativas[pos_k] = False
            ativas[pos_m] = False

            quantidade += 2

        # Continua a contagem a partir das próximas posições

        pos_k = (pos_k + 1) % n
        pos_m = (pos_m - 1) % n

    # Os grupos são separados por vírgula: "  4  8,  9  5, ..."
    print(",".join(resultado))
```

<a id="1162"></a>
### 1162 · Organizador de Vagões

**Assunto:** Contagem de trocas (insertion sort) · **Código do professor:** ✅ Correto

**Ideia:** Cada troca de vizinhos fora de ordem é contada. O total é o número de inversões.

**Pegadinhas:** Com L até 50, O(n²) é suficiente.

```python
# 1162 - Organizador de Vagões
# Assunto: ordenação contando trocas (insertion sort).
# Cada troca de dois vagões vizinhos fora de ordem conta 1. O total é
# o número de inversões da sequência.
casos = int(input())

for _ in range(casos):

    n = int(input())

    vagoes = list(map(int, input().split()))

    trocas = 0

    for i in range(1, n):

        j = i

        # Leva o vagão j para a esquerda enquanto ele for menor que o anterior
        while j > 0 and vagoes[j] < vagoes[j - 1]:

            # Troca os dois vizinhos (o Python troca numa linha só)
            vagoes[j], vagoes[j - 1] = vagoes[j - 1], vagoes[j]

            trocas += 1

            j -= 1

    print(f"Optimal train swapping takes {trocas} swaps.")
```

<a id="1167"></a>
### 1167 · Acampamento de Férias

**Assunto:** Lista circular (Josefo) · **Código do professor:** ❌ BUG de lógica (quebra no exemplo)

**Ideia:** A próxima contagem usa a ficha da criança que ACABOU de sair e começa na criança ao lado dela. Ímpar anda num sentido, par no outro.

**Pegadinhas:** O professor usava a ficha de quem ficou no lugar da criança removida. Na 1ª rodada, a contagem começa na criança ao lado da primeira.

```python
# 1167 - Acampamento de Férias
# Assunto: lista circular (problema de Josefo).
# A criança sorteada sai do círculo, e o valor da ficha DELA define a
# próxima contagem: ímpar anda num sentido, par anda no outro. A última
# que sobrar vence.
while True:

    n = int(input())

    if n == 0:
        break

    criancas = []

    for _ in range(n):
        nome, valor = input().split()
        # Cada criança é [nome, valor da ficha]
        criancas.append([nome, int(valor)])

    # CORREÇÃO: a contagem seguinte usa a ficha da criança que ACABOU DE SAIR
    # (o original usava a ficha de quem ficou no lugar dela) e começa na
    # criança ao lado de quem saiu. Ímpar = sentido da lista (posição + 1),
    # par = sentido contrário (posição - 1).
    posicao = 0
    valor = criancas[0][1]
    primeira = True

    while len(criancas) > 1:

        if valor % 2 == 1:
            # Na 1ª rodada, conta a partir da criança 1 (ao lado da 0);
            # depois, a partir de quem ocupou o lugar da que saiu.
            inicio = posicao + 1 if primeira else posicao
            posicao = (inicio + valor - 1) % len(criancas)
        else:
            # Par: anda para trás. O % com número negativo dá a volta: -1 % 5 = 4
            posicao = (posicao - valor) % len(criancas)

        primeira = False
        # pop tira a criança da lista e devolve ela; [1] pega o valor da ficha
        valor = criancas.pop(posicao)[1]

    print(f"Vencedor(a): {criancas[0][0]}")
```

<a id="1211"></a>
### 1211 · Lista Telefônica Econômica

**Assunto:** Ordenação + prefixo comum · **Código do professor:** ✅ Correto

**Ideia:** Ordena os telefones; a economia é a soma do prefixo em comum de cada número com o anterior.

**Pegadinhas:** Lê até EOF. Todos os telefones de um caso têm o mesmo tamanho.

```python
# 1211 - Lista Telefônica Econômica
# Assunto: ordenação + prefixo comum.
# Ordenando os telefones, cada número fica ao lado do mais parecido com
# ele. A economia é a soma dos dígitos iniciais iguais aos do número anterior.
# Lê casos até o fim do arquivo (EOF).
while True:

    try:
        n = int(input())
    except EOFError:
        break

    telefones = []

    for _ in range(n):
        telefones.append(input().strip())

    telefones.sort()

    economia = 0

    for i in range(1, n):

        anterior = telefones[i - 1]
        atual = telefones[i]

        j = 0

        # Conta quantos dígitos do começo são iguais aos do número anterior
        while j < len(atual) and atual[j] == anterior[j]:
            j += 1

        economia += j

    print(economia)
```

<a id="1215"></a>
### 1215 · Primeiro Dicionário de Andy

**Assunto:** set + ordenação · **Código do professor:** ✅ Correto

**Ideia:** Junta todas as palavras (só letras), em minúsculo, num `set` e imprime ordenado.

**Pegadinhas:** O repositório não tem o .png; conferido com entradas aleatórias contra outra solução.

```python
# 1215 - Primeiro Dicionário de Andy
# Assunto: conjunto (set) + ordenação.
# Junta todas as palavras do texto, em minúsculas e sem repetir, e imprime
# em ordem alfabética.
#
# re é a biblioteca de expressões regulares. re.findall(r"[a-zA-Z]+", linha)
# devolve todas as sequências de letras da linha: "Hello, world" vira
# ['Hello', 'world'].
import re

# set não guarda repetidos
palavras = set()

while True:

    try:
        linha = input()
    except EOFError:
        break

    for palavra in re.findall(r"[a-zA-Z]+", linha):
        palavras.add(palavra.lower())

# sorted(set) devolve uma lista em ordem alfabética
for palavra in sorted(palavras):
    print(palavra)
```

<a id="1259"></a>
### 1259 · Pares e Ímpares

**Assunto:** Ordenação · **Código do professor:** ✅ Correto

**Ideia:** Separa pares e ímpares: pares em ordem crescente e depois ímpares em ordem decrescente (`reverse=True`).

**Pegadinhas:** Um número por linha, tanto na entrada quanto na saída.

```python
# 1259 - Pares e Ímpares
# Assunto: ordenação.
# Primeiro os pares em ordem crescente, depois os ímpares em ordem decrescente.
n = int(input())

pares = []
impares = []

for _ in range(n):

    numero = int(input())

    # % 2 é o resto da divisão por 2: resto 0 = par
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

pares.sort()
# reverse=True ordena do maior para o menor
impares.sort(reverse=True)

for numero in pares:
    print(numero)

for numero in impares:
    print(numero)
```

<a id="1523"></a>
### 1523 · Estacionamento Linear

**Assunto:** Pilha · **Código do professor:** ❌ BUG de lógica

**Ideia:** O estacionamento é um corredor com uma entrada só, ou seja, uma pilha. Ordena por chegada, tira os carros que já saíram e confere capacidade e ordem.

**Pegadinhas:** Se o carro que entra sai DEPOIS do carro logo abaixo, ele bloqueia esse carro: é impossível. O professor tinha `pass` nesse ponto. Sem .png no repositório; conferido contra uma simulação.

```python
# 1523 - Estacionamento Linear
# Assunto: pilha.
# O estacionamento é um corredor com uma entrada só: o último carro que
# entra é o primeiro que pode sair. A pilha guarda o horário de saída
# de cada carro. É impossível se faltar vaga ou se um carro bloquear
# a saída de outro.
while True:

    n, capacidade = map(int, input().split())

    if n == 0 and capacidade == 0:
        break

    carros = []

    for _ in range(n):
        entrada, saida = map(int, input().split())
        carros.append((entrada, saida))

    # Ordena pelo horário de chegada (o 1º item de cada tupla)
    carros.sort()

    pilha = []
    possivel = True

    for entrada, saida in carros:

        # Antes de entrar, retire os carros
        # que já possuem horário de saída.
        while pilha and pilha[-1] <= entrada:
            pilha.pop()

        # Verifica a capacidade
        if len(pilha) >= capacidade:
            possivel = False
            break

        # O carro entra
        pilha.append(saida)

        # Se o carro do topo possui saída anterior
        # à saída de algum carro que está abaixo,
        # a ordem não pode ser respeitada.
        # CORREÇÃO: o original tinha "pass" aqui e nunca marcava como impossível.
        # Se o carro que entrou sai DEPOIS do que está logo abaixo dele, ele
        # bloqueia a saída daquele carro (o estacionamento é uma pilha).
        if len(pilha) >= 2 and pilha[-1] > pilha[-2]:
            possivel = False
            break

    print("Sim" if possivel else "Nao")
```
