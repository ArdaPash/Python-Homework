n = int(input())
numbers = input().split()

for i in range(n):
    numbers[i] = int(numbers[i])

    print(numbers[0], numbers[-1])
    print(len(numbers)) 