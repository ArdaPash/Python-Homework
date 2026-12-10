attempts = 0

while True:
    age = int(input("Age: "))

    if 0 <= age <= 120:
        print("Valid age:", age)
        break

    attempts += 1
    print("Try again")

    if attempts >= 3:
        print("Giving up")
        break