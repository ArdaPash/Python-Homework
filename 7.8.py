balance = 1000
correct_pin = "1965"
pin_attempts = 0
logged_in = False

# PIN loop
while pin_attempts < 3:
    pin = input("PIN: ")

    if pin == correct_pin:
        print("Welcome!")
        logged_in = True
        break

    pin_attempts += 1

    if pin_attempts < 3:
        print("Wrong PIN,", 3 - pin_attempts, "tries left")
    else:
        print("Card blocked")


# Menu loop
if logged_in:
    operations = 0

    while True:
        choice = input("> ")

        if choice == "1":
            print("Balance:", balance)

        elif choice == "2":
            amount = int(input("Amount: "))

            if amount > 500:
                print("Max 500 per withdrawal")
                operations += 1
                continue

            if amount % 100 != 0:
                print("Multiples of 100 only")
                operations += 1
                continue

            if amount > balance:
                print("Insufficient balance")
                operations += 1
                continue

            balance -= amount
            operations += 1
            print("Dispensed", amount, "Balance:", balance)

        elif choice == "3":
            amount = float(input("Amount: "))

            if amount > 0:
                balance += amount
                operations += 1
                print("Deposited", amount, "Balance:", balance)
            else:
                print("Invalid amount")

        elif choice == "0":
            break

        else:
            print("Unknown option")

    print("Bye.", operations, "operations, final balance", balance)