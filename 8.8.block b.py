# 1. Prime test

n = int(input("Enter n: "))

prime = True
divisor = 0

for d in range(2, n):
    if n % d == 0:
        prime = False
        divisor = d
        break

if prime:
    print("Prime")
else:
    print("Not prime")
    print("Divisor:", divisor)


# 2. Palindrome

word = input("Enter a word: ")

palindrome = True

for i in range(len(word) // 2):
    if word[i] != word[len(word) - 1 - i]:
        palindrome = False
        break

if palindrome:
    print("Palindrome")
else:
    print("Not palindrome")


# 3. Run-length summary

text = input("Enter text: ")

current = text[0]
count = 1
result = ""

for i in range(1, len(text)):
    if text[i] == current:
        count += 1
    else:
        result += current + str(count) + " "
        current = text[i]
        count = 1

result += current + str(count)

print(result)