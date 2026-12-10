while True:
    n = int(input("Number (0 to stop): "))

    if n == 0:
        break

    if n < 2:
        print(n, "is not prime")
        continue

    found = 0

    for d in range(2, n):
        if n % d == 0:
            found = d
            break

    if found == 0:
        print(n, "is prime")
    else:
        print(n, "is not prime — divisible by", found)