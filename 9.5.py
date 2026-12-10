n = int(input("Enter N: "))

for k in range(1, n + 1):
    print(" " * (n - k), end="")
    print("*" * (2 * k - 1))