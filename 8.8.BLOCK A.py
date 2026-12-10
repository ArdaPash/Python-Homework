# 1. Print 1 to 20, multiples of 3 as Fizz

for i in range(1, 21):
    if i % 3 == 0:
        print("Fizz")
    else:
        print(i)


# 2. Sum of squares

n = int(input("Enter n: "))

total = 0

for i in range(1, n + 1):
    total += i * i

formula = n * (n + 1) * (2 * n + 1) // 6

print("Sum:", total)
print("Formula:", formula)


word = input("Enter a word: ")

reverse = ""

for i in range(len(word) - 1, -1, -1):
    reverse += word[i]

print("Reverse:", reverse)




sentence = input("Enter a sentence: ")
letter = input("Enter a  letter: ")

count = 0

for ch in sentence.lower():
    if ch == letter.lower():
        count += 1

print("Count:", count)



for row in range(4):
    for col in range(6):
        print("#", end="")
    print()


for row in range(4):
    for col in range(6):
        if row == 0 or row == 3 or col == 0 or col == 5:
            print("#", end="")
        else:
            print(" ", end="")
    print()