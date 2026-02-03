t = int(input())

for _ in range(t):
    n = int(input())

    if n == 1:
        print(1)
    elif n % 2 == 1:
        print(-1)
    else:
        ans = []

        for i in range(2, n + 1, 2):
            ans.append(i)

        for i in range(1, n + 1, 2):
            ans.append(i)

        print(*ans)
