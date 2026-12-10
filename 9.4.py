n = int(input("Enter N: "))

for row in range(1, n + 1):
    for star in range(row):
        print("*", end="")
    print()

for row in range(n, 0, -1):
    for star in range(row):
        print("*", end="")
    print()