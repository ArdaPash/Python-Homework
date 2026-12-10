n = 2

while n <= 50:
    print(n, end=" ")
    n += 2


print("\n")

n = int(input("Enter n: "))

if n < 0:
    print("Invalid number")
else:
    factorial = 1

    while n > 1:
        factorial *= n
        n -= 1

    print("Factorial:", factorial)
n = int(input("Enter a number: "))

reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reverse:", reverse)

n = 1
count = 0

while n * n < 500:
    print(n * n)
    count += 1
    n += 1

print("Count:", count)

count = 0
largest = None

while True:
    n = int(input("Enter a number (-1 to stop): "))

    if n == -1:
        break

    count += 1

    if largest is None or n > largest:
        largest = n

print("Count:", count)
print("Largest:", largest)