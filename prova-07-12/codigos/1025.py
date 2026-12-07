from bisect import bisect_left

caso = 1

while True:
    n, q = map(int, input().split())

    if n == 0 and q == 0:
        break

    marmores = []

    for _ in range(n):
        marmores.append(int(input()))

    marmores.sort()

    print(f"CASE# {caso}:")

    for _ in range(q):
        numero = int(input())

        pos = bisect_left(marmores, numero)

        if pos < n and marmores[pos] == numero:
            print(f"{numero} found at {pos+1}")
        else:
            print(f"{numero} not found")

    caso += 1