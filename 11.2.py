w = input("Word: ")
n = len(w)

if n % 2 == 1:
    print(w[n // 2])
else:
    print(w[n // 2 - 1 : n // 2 + 1])

print(w[: n // 2] + " | " + w[n // 2:])