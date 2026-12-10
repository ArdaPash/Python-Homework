n = int(input("Height: "))

for k in range(1, n + 1):
    print(" " * (n - k), end="")

    for num in range(1, k + 1):
        print(num, end="")

    for num in range(k - 1, 0, -1):
        print(num, end="")

    print()