t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    freq = [0] * 26
    for c in s:
        freq[ord(c) - ord('a')] += 1

    max_fr = max(freq)

    max_ch = ''
    for i in range(25, -1, -1):
        if freq[i] == max_fr:
            max_ch = chr(i + ord('a'))
            break

    change = -1
    for i in range(n):
        if freq[ord(s[i]) - ord('a')] == 1:
            change = i
            break

    if change == -1:
        change = 0

    s = list(s)
    s[change] = max_ch

    print("".join(s))
