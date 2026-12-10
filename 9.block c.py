import random

drawn = []

while len(drawn) < 3:
    number = random.randint(1, 10)

    if number not in drawn:
        drawn.append(number)

guesses = []

for i in range(3):
    guess = int(input(f"Guess {i + 1} (1-10): "))
    guesses.append(guess)

matches = 0

for guess in set(guesses):
    if guess in drawn:
        matches += 1

print("Drawn numbers:", drawn)
print("Matched:", matches)