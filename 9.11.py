low = 1
high = 100
tries = 0

while low <= high:
    guess = (low + high) // 2
    tries += 1

    answer = input(f"Is it {guess}? (h/l/y): ").lower()

    if answer == "y":
        print(f"Got it in {tries} tries")
        break
    elif answer == "h":
        low = guess + 1
    elif answer == "l":
        high = guess - 1
    else:
        print("Enter h, l or y")

if low > high:
    print("You cheated!")