n = int(input("Number: "))
d = 2

while n > 1:
    while n % d == 0:
        print(d, end=" ")
        n //= d

    d += 1

print()