n = int(input("Enter the number of lines: "))

words = {}

for i in range(n):
    line = input("Enter a line of text: ").split()

    for word in line:
        if word in words:
            words[word] += 1
        else:
            words[word] = 1

result = sorted(words, key=lambda x: (-words[x], x))

print(result[0])
