secret = "ardababaniz"
guessed = []

while True:
    display = ""

    for letter in secret:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)

    if "_" not in display:
        print("You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter one letter")
        continue

    if guess in guessed:
        print("Already guessed")
        continue

    guessed.append(guess)

    if guess in secret:
        print("Correct!")
    else:
        print("Wrong!")