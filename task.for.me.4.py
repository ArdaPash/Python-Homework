n = int(input())

numbers = input().split()

for i in range(n):
    numbers[i] = int(numbers[i])

extra = input().split()
numbers.extend([int(extra[0]), int(extra[1])])

values = input().split()
i = int(values[0])
x = int(values[1])

numbers.insert(i, x)

y = int(input())
numbers.append(y)

print(numbers)