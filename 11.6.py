word = input("Word: ")
shift = int(input("Shift amount: "))

alphabet = "abcdefghijklmnopqrstuvwxyz"
result = ""

for ch in word:
    i = alphabet.find(ch)

    if i != -1:
        result += alphabet[(i + shift) % 26]
    else:
        result += ch

print("Cipher:", result)