while True:
    print("\n1 - Water: 5")
    print("2 - Juice: 10")
    print("3 - Snack: 15")
    print("exit - Exit")

    choice = input("Choose: ")

    if choice == "exit":
        break

    if choice == "1":
        price = 5
        item = "Water"
    elif choice == "2":
        price = 10
        item = "Juice"
    elif choice == "3":
        price = 15
        item = "Snack"
    else:
        print("Unknown option")
        continue

    money = 0

    while money < price:
        coin = int(input("Insert coin (1, 2, 5, 10): "))

        if coin == 1 or coin == 2 or coin == 5 or coin == 10:
            money += coin
        else:
            print("Invalid coin")

    print("Dispensed:", item)
    print("Change:", money - price)

n = 1

while n <= 5:
    print(n)
    # Fix: n += 1

n = 1

while n <= 5:
    print(n)
    n -= 1
    # Fix: n += 1

n = 0

while n != 10:
    n += 3
    # Fix: use n < 10

n = 0

while n < 10:
    if n % 2 == 0:
        # Fix: increase n before continue
        n += 1
        continue

    print(n)
    n += 1