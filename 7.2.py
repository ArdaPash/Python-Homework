n = int(input("Enter n: "))

i = 1
sum = 0

while i <= n:
    sum = sum + i
    i = i + 1

average = sum / n

print("Sum:", sum)
print("Average:", round(average, 2))