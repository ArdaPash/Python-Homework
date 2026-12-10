n = int(input("N: "))
count = 0

for num in range(2, n + 1):
    found = 0

    for d in range(2, num):
        if num % d == 0:
            found = d
            break

    if found == 0:
        print(num, end=" ")
        count += 1

print()
print("Count:", count)