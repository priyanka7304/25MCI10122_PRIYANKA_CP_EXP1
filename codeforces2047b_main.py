test_cases = int(input())

for i in range(test_cases):
    length = int(input())
    word = input().strip()

    count = [0] * 26
    for ch in word:
        count[ord(ch) - ord('a')] += 1

    highest = max(count)

    most_common_letter = 0
    for i in range(25, -1, -1):
        if count[i] == highest:
            most_common_letter = i
            break

    smallest = float('inf')
    least_common_letter = 0
    for i in range(26):
        if count[i] > 0 and count[i] < smallest:
            smallest = count[i]
            least_common_letter = i

    word_chars = list(word)

    for i in range(length):
        if ord(word_chars[i]) - ord('a') == least_common_letter:
            word_chars[i] = chr(most_common_letter + ord('a'))
            break

    print("".join(word_chars))
