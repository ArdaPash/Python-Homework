n = int(input())

temperatures = input().split()

total = 0
count = 0

for i in range(n):
    temperatures[i] = int(temperatures[i])
    total += temperatures[i]

    if temperatures[i] > 20:
        count += 1

average = total / n

print(count)
print(f"{average:.1f}")