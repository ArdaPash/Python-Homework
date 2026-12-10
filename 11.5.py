sentence = input("Sentence: ").strip()
words = sentence.split()

longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

capitalised = ""

for word in words:
    capitalised += word[0].upper() + word[1:] + " "

print("Longest word:", longest)
print("Length:", len(longest))
print("With dashes:", "-".join(words))
print("Capitalised:", capitalised.strip())