text = input("Text: ")

characters = len(text)
letters = 0
digits = 0
other = 0
words = 0
longest = ""
current = ""

for ch in text:
    if ch.isalpha():
        letters += 1
        current += ch
    elif ch.isdigit():
        digits += 1
        current += ch
    else:
        other += 1

        if ch == " ":
            words += 1

            if len(current) > len(longest):
                longest = current

            current = ""

if current != "":
    words += 1

    if len(current) > len(longest):
        longest = current

print("Characters:", characters)
print("Letters:", letters)
print("Digits:", digits)
print("Other:", other)
print("Words:", words)
print("Longest:", longest, "(" + str(len(longest)) + ")")

for v in "aeiou":
    count = 0

    for ch in text.lower():
        if ch == v:
            count += 1

    print(v + ": " + "*" * count)