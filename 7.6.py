total = 0

while True:
    print("\n1 - Add a number")
    print("2 - Show total")
    print("3 - Reset")
    print("0 - Exit")

    choice = int(input("Choose: "))

    if choice == 1:
        number = float(input("Number: "))
        total += number

    elif choice == 2:
        print("Total:", total)

    elif choice == 3:
        total = 0
        print("Total reset")

    elif choice == 0:
        break

    else:
        print("Unknown option")