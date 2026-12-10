word = input("Enter a word: ")
shift = int(input("Enter shift (1-25): "))

result = ""

for ch in word:
    if ch.isalpha():
        new = chr((ord(ch) - 97 + shift) % 26 + 97)
        result += new
    else:
        result += ch

print(result)