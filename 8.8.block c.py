import random

# Multiplication Quiz

score = 0

for i in range(10):
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    answer = int(input(str(a) + " x " + str(b) + " = "))

    if answer == a * b:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Answer:", a * b)

print("Score:", score, "/ 10")

print("*" * score)


# BONUS - ATM

balance = 1000

while True:
    print("1 - Check balance")
    print("2 - Deposit")
    print("3 - Withdraw")
    print("4 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        money = float(input("Deposit: "))
        balance += money

    elif choice == "3":
        money = float(input("Withdraw: "))

        if money <= balance:
            balance -= money
            print("Money withdrawn")
        else:
            print("Not enough money")

    elif choice == "4":
        print("Goodbye")
        break

    else:
        print("Invalid choice")