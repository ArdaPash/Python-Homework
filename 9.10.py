import random

secret = random.randint(1, 100)
tries = 0

while tries < 7:
    guess = int(input("Your guess: "))

    if guess < 1 or guess > 100:
        print("1-100 only")
        continue

    tries += 1

    if guess == secret:
        print(f"Correct in {tries} tries!")
        break
    elif guess < secret:
        print("higher")
    else:
        print("lower")

if tries == 7 and guess != secret:
    print(f"You lost, it was {secret}")