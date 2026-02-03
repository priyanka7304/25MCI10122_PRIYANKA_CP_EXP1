t = int(input())

for i in range(t):
    n = int(input())

    if n < 5:
        print(-1)
        continue

    p = []

    # Add all odd numbers except 5
    for i in range(1, n + 1, 2):
        if i != 5:
            p.append(i)

    # Add the bridge pair 5 and 4
    p.append(5)
    p.append(4)

    # Add all even numbers except 4
    for i in range(2, n + 1, 2):
        if i != 4:
            p.append(i)

    print(*p)