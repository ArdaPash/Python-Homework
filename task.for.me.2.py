n = int(input())
numbers = input().split()
for i in range(n):
    numbers[i] = int(numbers[i])

print(numbers[:3])
print(numbers[::2])
print(numbers[::-1])