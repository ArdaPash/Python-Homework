import random

best = 8
games = 0

while True:
    secret = random.randint(1, 100)
    tries = 0
    won = False

    while tries < 7:
        guess = int(input("Your guess: "))

        if guess < 1 or guess > 100:
            print("1-100 only")
            continue

        tries += 1

        if guess == secret:
            print(f"Correct in {tries} tries!")
            won = True
            break
        elif guess < secret:
            print("higher")
        else:
            print("lower")

    if not won:
        print(f"You lost, it was {secret}")

    games += 1

    if won and tries < best:
        best = tries

    again = input("Play again? (y/n): ").lower()

    if again == "n":
        break

if best == 8:
    print(f"No wins in {games} games")
else:
    print(f"Best: {best} tries in {games} games")