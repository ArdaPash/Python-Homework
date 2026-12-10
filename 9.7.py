n = int(input("Number: "))
found = 0

for d in range(2, n):
    if n % d == 0:
        found = d
        break

if found == 0:
    print(n, "is prime")
else:
    print(n, "is not prime — divisible by", found)