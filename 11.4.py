sentence = input("Sentence: ").strip()

if sentence:
    sentence = sentence[0].upper() + sentence[1:]

if not sentence.endswith("."):
    sentence += "."

print(sentence)
print("Words:", len(sentence.split()))

low = sentence.lower()
vowels = (
    low.count("a")
    + low.count("e")
    + low.count("i")
    + low.count("o")
    + low.count("u")
)

print("Vowels:", vowels)
print("'text' at:", sentence.find("text"))