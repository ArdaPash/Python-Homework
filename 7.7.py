import random

secret = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("Guess: "))

    if guess < 1 or guess > 100:
        print("Guess must be between 1 and 100")
        continue

    tries += 1

    if guess < secret:
        print("Higher")

    elif guess > secret:
        print("Lower")

    else:
        print("Correct!")
        print("Tries:", tries)
        break